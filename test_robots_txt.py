from robots_txt import RobotsTxt, allow_all, block_all


def test_basic_group():
    out = RobotsTxt().add_group("*", disallow=["/admin"]).render()
    assert "User-agent: *" in out
    assert "Disallow: /admin" in out


def test_empty_group_allows_all():
    out = RobotsTxt().add_group("*").render()
    assert "User-agent: *" in out
    assert "Disallow:" in out


def test_multiple_groups_and_sitemap():
    out = (
        RobotsTxt()
        .add_group("*", disallow=["/x"])
        .add_group("Googlebot", allow=["/"])
        .add_sitemap("https://example.com/sitemap.xml")
        .render()
    )
    assert out.count("User-agent:") == 2
    assert "Sitemap: https://example.com/sitemap.xml" in out


def test_block_all():
    out = block_all()
    assert "User-agent: *" in out
    assert "Disallow: /" in out


def test_allow_all_with_sitemap():
    out = allow_all(sitemap="https://example.com/sitemap.xml")
    assert "Sitemap:" in out


if __name__ == "__main__":
    test_basic_group()
    test_empty_group_allows_all()
    test_multiple_groups_and_sitemap()
    test_block_all()
    test_allow_all_with_sitemap()
    print("all tests passed")
