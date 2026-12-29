# recovery log

### day-01 - i missed part of a number
after cleaning, i looked through the messages and noticed one contact number was not fully hidden.
my rule caught the first 5 digits, but the next two groups of 3 digits were still showing.

i used a safe display that turns letters and numbers into placeholders, then checked that row in the original sample.
the number was written like `##### ### ###`.
my first rule did not cover the spaces and extra groups.

i updated the rule to cover up to two more groups of 3 digits.
i also changed the test. it now checks that the whole number is hidden, and that a menu option like `2` still stays readable.
i rebuilt the csv and all 13 tests passed.

my first test only checked a number with no spaces.
next time i want to look at the actual cleaned text too, not just whether the test passes.
