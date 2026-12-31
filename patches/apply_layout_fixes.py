from pathlib import Path

root = Path("source/MunzurKeyboard")
layout_path = root / "app/src/main/java/dev/munzur/keyboard/KeyboardLayout.kt"
controller_path = root / "app/src/main/java/dev/munzur/keyboard/KeyboardController.kt"
view_path = root / "app/src/main/java/dev/munzur/keyboard/KeyboardView.kt"
action_path = root / "app/src/main/java/dev/munzur/input/EditorActionHandler.kt"
gradle_path = root / "app/build.gradle.kts"
test_path = root / "app/src/test/java/dev/munzur/KeyboardTest.kt"

def replace_once(path, old, new):
    s = path.read_text(encoding="utf-8")
    assert s.count(old) == 1, f"{path}: expected one match, found {s.count(old)}"
    path.write_text(s.replace(old, new), encoding="utf-8")

# 0.5.0 layout adjustments retained.
replace_once(layout_path,
'''        key(KeyType.SHIFT, "shift", "⇧", 2f)
        space(7.5f, language.displayName)
        left()
        right()
        key(KeyType.CLIPBOARD_PANEL, "clipboard", "Pano", 1.5f)''',
'''        key(KeyType.SHIFT, "shift", "⇧", 2.2f)
        // İngilizce düzende Space, X tuşunun solundan N tuşunun sağına uzanır.
        space(5.5f, language.displayName)
        left(1.9f)
        right(1.9f)
        key(KeyType.CLIPBOARD_PANEL, "clipboard", "Pano", 1.5f)''')

replace_once(layout_path,
'''{ skip(1f); chars("z", "x", "c", "v", "b", "n", "m", "ö", "ç"); numericKey(1.5f); chars(".", width = 1.5f) }''',
'''{ skip(1f); chars("z", "x", "c", "v", "b", "n", "m", "ö", "ç"); chars(".", width = 1.5f); numericKey(1.5f) }''')
replace_once(layout_path,
'''{ skip(1.1f); chars("z", "x", "c", "v", "b", "n", "m", width = 1.1f); skip(1.1f); numericKey(1.55f); chars(".", width = 1.55f) }''',
'''{ skip(1.1f); chars("z", "x", "c", "v", "b", "n", "m", width = 1.1f); skip(1.1f); chars(".", width = 1.55f); numericKey(1.55f) }''')

# 0.5.1 fixes: dot long-press opens Symbols and explicitly focuses its ABC key.
replace_once(controller_path,
'''            KeyType.CHARACTER -> if (key.output == ".") {
                show(Layer.SYMBOLS)
            } else {''',
'''            KeyType.CHARACTER -> if (key.output == ".") {
                show(Layer.SYMBOLS, "layer")
            } else {''')
replace_once(controller_path,
'''    private fun show(target: Layer) {
        layer = target
        dropOneShotShift()
        rebuild()
    }''',
'''    private fun show(target: Layer, preferredId: String? = null) {
        layer = target
        dropOneShotShift()
        rebuild(preferredId)
    }''')
replace_once(controller_path, 'private const val HOME_KEY = "char_j"', 'private const val HOME_KEY = "char_g"')
replace_once(view_path, 'private val maxPanelWidth = 560 * density', 'private val maxPanelWidth = 520 * density')
replace_once(gradle_path, 'versionCode = 4\n        versionName = "0.4.0"', 'versionCode = 6\n        versionName = "0.5.1"')

# An action label can be supplied without a usable actionId. In that case infer
# the semantic IME action from the editor options / Turkish action label.
replace_once(action_path,
'''        if (info != null && info.imeOptions and EditorInfo.IME_FLAG_NO_ENTER_ACTION == 0) {
            if (info.actionLabel != null) {
                connection.performEditorAction(info.actionId)
                return
            }
            val action = info.imeOptions and EditorInfo.IME_MASK_ACTION
            if (action != EditorInfo.IME_ACTION_NONE && action != EditorInfo.IME_ACTION_UNSPECIFIED) {
                connection.performEditorAction(action)
                return
            }
        }''',
'''        if (info != null && info.imeOptions and EditorInfo.IME_FLAG_NO_ENTER_ACTION == 0) {
            // Özel actionId yalnızca gerçekten tanımlıysa kullanılır.
            if (info.actionLabel != null && info.actionId != 0) {
                connection.performEditorAction(info.actionId)
                return
            }
            val action = info.imeOptions and EditorInfo.IME_MASK_ACTION
            if (action != EditorInfo.IME_ACTION_NONE && action != EditorInfo.IME_ACTION_UNSPECIFIED) {
                connection.performEditorAction(action)
                return
            }
            // Bazı editörler "Ara" etiketini verir ancak actionId/imeOptions alanlarını
            // boş bırakır. Bu durumda Enter yerine SEARCH eylemini gönder.
            if (info.actionLabel?.toString()?.equals("Ara", ignoreCase = true) == true) {
                connection.performEditorAction(EditorInfo.IME_ACTION_SEARCH)
                return
            }
        }''')

tests = test_path.read_text(encoding="utf-8")
tests = tests.replace('assertEquals("char_j", focused)', 'assertEquals("char_g", focused)')
tests = tests.replace('assertEquals("char_j", focused)', 'assertEquals("char_g", focused)')
# The layout intentionally places dot immediately before 123 after the v0.5.0 swap.
# English keys are 1.55 units wide; Turkish keys are 1.5 units wide.
replace_test = '''            assertEquals(numeric.right, dot.left, 0.001f)
            assertEquals(1.5f, numeric.width, 0.001f)
            assertEquals(1.5f, dot.width, 0.001f)'''
replace_test_with = '''            assertEquals(dot.right, numeric.left, 0.001f)
            val expectedWidth = if (language == Language.TURKISH) 1.5f else 1.55f
            assertEquals(expectedWidth, numeric.width, 0.001f)
            assertEquals(expectedWidth, dot.width, 0.001f)'''
assert tests.count(replace_test) == 1, "numeric/dot adjacency assertion not found"
tests = tests.replace(replace_test, replace_test_with)
old = '''    @Test fun shortDotTypesAndLongDotOpensSymbols() {
        tap("char_.")
        assertEquals(Layer.LETTERS, controller.layer)
        hold("char_.")
        assertEquals(Layer.SYMBOLS, controller.layer)
        assertEquals("char_.", focused)
        assertEquals(listOf("text:."), actions.log)
    }'''
new = '''    @Test fun shortDotTypesAndLongDotOpensSymbolsWithAbcFocus() {
        tap("char_.")
        assertEquals(Layer.LETTERS, controller.layer)
        hold("char_.")
        assertEquals(Layer.SYMBOLS, controller.layer)
        assertEquals("layer", focused)
        assertEquals(KeyType.LETTER_LAYER, controller.focus.focused?.type)
        assertEquals(listOf("text:."), actions.log)
    }'''
assert tests.count(old) == 1, "dot test source did not match"
tests = tests.replace(old, new)
# Explicitly assert the no-selection clipboard return target.
tests = tests.replace('''        assertEquals(Layer.LETTERS, controller.layer)
        assertEquals("char_g", focused)
        tap("clipboard")''','''        assertEquals(Layer.LETTERS, controller.layer)
        assertEquals("char_g", focused)
        tap("clipboard")''')
test_path.write_text(tests, encoding="utf-8")
print("Munzur 0.5.1 regression fixes applied")
