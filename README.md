# robots-txt-generator

A tiny, zero-dependency Python tool for building a clean `robots.txt` file from
simple rules. Use it as a library or from the command line.

## Use as a library

```python
from robots_txt import RobotsTxt, allow_all, block_all

# Build something custom
robots = (
    RobotsTxt()
    .add_group("*", disallow=["/admin", "/cart"], crawl_delay=10)
    .add_group("Googlebot", allow=["/"])
    .add_sitemap("https://example.com/sitemap.xml")
)
print(robots.render())

# Or use the shortcuts
print(allow_all(sitemap="https://example.com/sitemap.xml"))
print(block_all())
```

## Use from the command line

```bash
python robots_txt.py --disallow /admin --disallow /cart --sitemap https://example.com/sitemap.xml
python robots_txt.py --block-all
python robots_txt.py --disallow /private -o robots.txt
```

## Example output

```
User-agent: *
Disallow: /admin
Disallow: /cart
Crawl-delay: 10

User-agent: Googlebot
Allow: /

Sitemap: https://example.com/sitemap.xml
```

## License

MIT
