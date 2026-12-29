# Recovery log

## Day 1 — Incomplete masking of a grouped number

I expected the long-number rule to hide the complete contact number. It replaced the first five digits but left two groups of three digits visible.

I checked the processed messages using a display that replaced letters and digits with placeholders. One line showed `[NUMBER] ### ###`. After excluding URLs and mentions, the source showed the pattern `##### ### ###` in one record.

I extended the rule to include up to two following groups of three digits. The masking test now checks that the entire synthetic number disappears while a separate menu option stays readable. I rebuilt the CSV and all 13 tests passed.

A passing test for one continuous number did not cover the spacing used in the actual file. I will check the shape of the output as well as the number of matches.
