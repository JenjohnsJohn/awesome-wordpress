def enabled(options):
    return options.get("show_banner", "1") == "1"


if __name__ == "__main__":
    assert enabled({})
    assert not enabled({"show_banner":"0"})
    assert enabled({"show_banner":"1"})
    print("All examples passed")
