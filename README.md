# Date Formatter

This small Python script converts dates from the format `"Month day, year"` (for example, `December 6, 2025`) to the ISO format `YYYY-MM-DD` (for example, `2025-12-06`).  

## How it works

- The script defines a function `format_date(date_string)` that:
  - Uses `datetime.strptime` with the format `"%B %d, %Y"` to parse the input string into a `datetime` object.  
  - Uses `strftime("%Y-%m-%d")` to return the date as a zero‑padded `YYYY-MM-DD` string. [web:18][web:21]

## Example
