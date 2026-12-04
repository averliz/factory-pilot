from pilot import slugify, word_count


def test_word_count_splits_on_any_whitespace():
    assert word_count("one  two\tthree\nfour") == 4


def test_word_count_of_blank_text_is_zero():
    assert word_count("   ") == 0


def test_slugify_strips_accents_and_punctuation():
    assert slugify("Héllo, World!") == "hello-world"


def test_slugify_collapses_separators():
    assert slugify("  a -- b__c  ") == "a-b-c"
