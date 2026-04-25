# notes / todos

things I've noticed but havent fixed:

- saucedemo logout is flaky on CI. cant repro locally.
  is it a timing thing on the menu animation? not sure.
- ci is slow. like 10 mins per push slow. need to look at caching.
- session-scoped context might be causing weird state between tests
  but disabling it made the suite even slower. tradeoff.
- the xpath selector in test_inventory_sort.py is gross. couldnt find
  a data-test for "nth product card" — saucedemo only exposes per-name.
- pytest-rerunfailures hides flakes. should turn it off and actually
  fix things. someday.
- maybe split api + ui into different jobs? api takes 2s, ui takes 8min.
- look into pytest-playwright instead of bare playwright. would clean
  up some of the fixture noise.

leaving here for now — picking back up next sprint.
