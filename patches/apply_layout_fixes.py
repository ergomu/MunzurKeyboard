from pathlib import Path

root = Path("source/MunzurKeyboard")
focus_path = root / "app/src/main/java/dev/munzur/keyboard/FocusManager.kt"
test_path = root / "app/src/test/java/dev/munzur/KeyboardTest.kt"

focus = focus_path.read_text(encoding="utf-8")
old_focus = """        val x = anchorX ?: from.bounds.centerX
        anchorX = x
        return row.minWithOrNull(
"""
new_focus = """        // Ara tuşundan aşağı inerken 123, nokta tuşuyla aynı yatay bölgede
        // bulunabilir. Bu geçişte katman tuşu semantik olarak birincil hedeftir.
        if (down && from.type == KeyType.ACTION) {
            row.firstOrNull { it.type == KeyType.NUMERIC_LAYER }?.let { return it }
        }

        val x = anchorX ?: from.bounds.centerX
        anchorX = x
        return row.minWithOrNull(
"""
assert focus.count(old_focus) == 1, "FocusManager hedef kodu beklenen sayıda bulunamadı"
focus_path.write_text(focus.replace(old_focus, new_focus), encoding="utf-8")

tests = test_path.read_text(encoding="utf-8")
old_width = """            assertEquals(numeric.right, dot.left, 0.001f)
            assertEquals(1.5f, numeric.width, 0.001f)
            assertEquals(1.5f, dot.width, 0.001f)
"""
new_width = """            val expectedWidth = if (language == Language.TURKISH) 1.5f else 1.55f
            assertEquals(numeric.right, dot.left, 0.001f)
            assertEquals(expectedWidth, numeric.width, 0.001f)
            assertEquals(expectedWidth, dot.width, 0.001f)
"""
assert tests.count(old_width) == 1, "Genişlik testi hedefi beklenen sayıda bulunamadı"
tests = tests.replace(old_width, new_width)

anchor = """    @Test fun verticalNavigationAroundNewRightSide() {
"""
new_test = """    @Test fun actionMovesDownToNumericLayerInBothLanguages() {
        for (language in Language.values()) {
            val focus = FocusManager()
            focus.setKeys(KeyboardLayout.build(Layer.LETTERS, language))
            assertTrue(focus.focus("backspace"))
            assertTrue(focus.move(Direction.DOWN))
            assertEquals("action", focus.focused?.id)
            assertTrue(focus.move(Direction.DOWN))
            assertEquals("layer", focus.focused?.id)
        }
    }

    @Test fun verticalNavigationAroundNewRightSide() {
"""
assert tests.count(anchor) == 1, "D-pad test ekleme noktası beklenen sayıda bulunamadı"
tests = tests.replace(anchor, new_test)
test_path.write_text(tests, encoding="utf-8")

print("Patched FocusManager.kt and KeyboardTest.kt")
