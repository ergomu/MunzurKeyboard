from pathlib import Path

root = Path("source/MunzurKeyboard")
layout_path = root / "app/src/main/java/dev/munzur/keyboard/KeyboardLayout.kt"
controller_path = root / "app/src/main/java/dev/munzur/keyboard/KeyboardController.kt"
view_path = root / "app/src/main/java/dev/munzur/keyboard/KeyboardView.kt"
gradle_path = root / "app/build.gradle.kts"
test_path = root / "app/src/test/java/dev/munzur/KeyboardTest.kt"

def replace_once(path, old, new):
    s = path.read_text(encoding="utf-8")
    assert s.count(old) == 1, f"{path}: expected one match"
    path.write_text(s.replace(old, new), encoding="utf-8")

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

replace_once(controller_path,
'''            KeyType.CHARACTER -> if (key.output == ".") {
                show(Layer.SYMBOLS)
            } else {''',
'''            KeyType.CHARACTER -> if (key.output == ".") {
                show(Layer.LETTERS, "layer")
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
replace_once(view_path, 'private val maxPanelWidth = 560 * density', 'private val maxPanelWidth = 520 * density')
replace_once(gradle_path, 'versionCode = 4\n        versionName = "0.4.0"', 'versionCode = 5\n        versionName = "0.5.0"')

tests = test_path.read_text(encoding="utf-8")
old = '''            assertEquals(numeric.right, dot.left, 0.001f)
            assertEquals(1.5f, numeric.width, 0.001f)
            assertEquals(1.5f, dot.width, 0.001f)'''
new = '''            assertEquals(dot.right, numeric.left, 0.001f)
            val expectedWidth = if (language == Language.TURKISH) 1.5f else 1.55f
            assertEquals(expectedWidth, numeric.width, 0.001f)
            assertEquals(expectedWidth, dot.width, 0.001f)'''
assert tests.count(old) == 1
tests = tests.replace(old, new)
old = '''    @Test fun shortDotTypesAndLongDotOpensSymbols() {
        tap("char_.")
        assertEquals(Layer.LETTERS, controller.layer)
        hold("char_.")
        assertEquals(Layer.SYMBOLS, controller.layer)
        assertEquals("char_.", focused)
        assertEquals(listOf("text:."), actions.log)
    }'''
new = '''    @Test fun shortDotTypesAndLongDotReturnsToLettersWithAbcFocus() {
        tap("char_.")
        assertEquals(Layer.LETTERS, controller.layer)
        hold("char_.")
        assertEquals(Layer.LETTERS, controller.layer)
        assertEquals("layer", focused)
        assertEquals(listOf("text:."), actions.log)
    }

    @Test fun englishSpaceSpansFromXStartToNEnd() {
        val keys = KeyboardLayout.build(Layer.LETTERS, Language.ENGLISH)
        val space = keys.first { it.id == "space" }.bounds
        val x = keys.first { it.id == "char_x" }.bounds
        val n = keys.first { it.id == "char_n" }.bounds
        assertEquals(x.left, space.left, 0.001f)
        assertEquals(n.right, space.right, 0.001f)
    }'''
assert tests.count(old) == 1
tests = tests.replace(old, new)
test_path.write_text(tests, encoding="utf-8")
print("Munzur 0.5.0 layout patch applied")
