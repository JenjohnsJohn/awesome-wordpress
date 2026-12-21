# Awesome WordPress options

Read a feature flag without losing an explicit off value.

## Decision

Pass a default to get_option and compare the stored value with an explicit convention such as the strings 1 and 0. A generic truthiness check can confuse an absent option with a deliberate zero. Check the return value after a fresh request as well as right after update_option.

## Reading path

1. [Choose an option scope](https://developer.wordpress.org/apis/options/)
2. [Check missing and stored values](https://developer.wordpress.org/reference/functions/get_option/)
3. [Understand unchanged writes](https://developer.wordpress.org/reference/functions/update_option/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def enabled(options):
    return options.get("show_banner", "1") == "1"

assert enabled({})
assert not enabled({"show_banner":"0"})
assert enabled({"show_banner":"1"})
```

## Limitations

This exercise covers only two stored strings. Multisite, filters, serialization and cache behavior require WordPress. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
