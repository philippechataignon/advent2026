tbl_csv(db$conn, "01/input.txt") |>
  rename(id = column0) |>
  count(id) |>
  collect() -> w1

w1 |>
  arrange(desc(n)) |>
  head(3) |>
  pull(id) |>
  prod()

w1 |>
  arrange(n) |>
  head(3) |>
  pull(id) |>
  prod()
