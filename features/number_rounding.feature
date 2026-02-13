Feature: Number rounding


Scenario Outline: Rounding a number up
Given number is "<number>"
And decimals number are "<decimals>"
When I round the number
Then I should be told "<answer>"

Examples:
| number | decimals | answer |
| 3.7 | 0 | 4 |
| 3.2 | 0 | 3 |
| 3.45 | 1 | 3.5 |
| 3.456 | 2 | 3.46 |
| 3.5 | 0 | 4 |
| -3.7 | 0 | -4 |
| -3.2 | 0 | -3 | 


