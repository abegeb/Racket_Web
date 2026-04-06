from __future__ import annotations

# Common category keys used across pills, rules, and code generation.
CAT_KEYWORD = "keyword"
CAT_BOOL_NULL = "bool_null"
CAT_FUNCTION = "function"
CAT_OPERATOR = "operator"
CAT_LOGIC = "logic"
CAT_CONDITION = "condition"
CAT_VARIABLE = "variable"
CAT_NUMBER = "number"
CAT_STRING = "string"
CAT_LIST_VALUE = "list_value"

# Frequently used labels.
LBL_DEFINE = "define"
LBL_LIST = "list"
LBL_RANGE = "range"
LBL_MAP = "map"
LBL_FILTER = "filter"
LBL_FOLDL = "foldl"
LBL_FOLDR = "foldr"
LBL_TAKE = "take"
LBL_SORT = "sort"
LBL_FIRST = "first"
LBL_REST = "rest"
LBL_EMPTY = "empty?"
LBL_TRUE = "#t"
LBL_FALSE = "#f"
LBL_EMPTY_LIST = "'()"

LIST_LIKE_SOURCE_LABELS = {LBL_LIST, LBL_RANGE}
BOOL_LITERAL_LABELS = {LBL_TRUE, LBL_FALSE}
FOLD_LABELS = {LBL_FOLDL, LBL_FOLDR}
MAP_FILTER_LABELS = {LBL_MAP, LBL_FILTER}
FIRST_REST_EMPTY_LABELS = {LBL_FIRST, LBL_REST, LBL_EMPTY}
