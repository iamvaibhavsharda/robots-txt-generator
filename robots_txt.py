"""robots-txt-generator

Build a clean ``robots.txt`` file from simple Python rules.
Standard library only.

robots.txt reference: https://developers.google.com/search/docs/crawling-indexing/robots/intro
"""


class RobotsTxt:
    """Accumulate crawl rules and render them as a ``robots.txt`` string."""

    def __init__(self):
        self._groups = []  # list of (user_agents, rules)
        self._sitemaps = []

    def add_group(self, user_agents, allow=None, disallow=None, crawl_delay=None):
        """Add a rule group for one or more user agents.

        ``user_agents`` may be a single string (e.g. ``"*"``) or a list.
        ``allow``/``disallow`` are lists of path strings.
        """
        if isinstance(user_agents, str):
            user_agents = [user_agents]
        rules = []
        for path in disallow or []:
            rules.append(("Disallow", path))
        for path in allow or []:
            rules.append(("Allow", path))
        if crawl_delay is not None:
            rules.append(("Crawl-delay", str(crawl_delay)))
        self._groups.append((list(user_agents), rules))
        return self

    def add_sitemap(self, url):
        self._sitemaps.append(url)
        return self

    def render(self):
        blocks = []
        for user_agents, rules in self._groups:
            lines = [f"User-agent: {ua}" for ua in user_agents]
            if not rules:
                # An empty group means "allow everything" for these agents.
                lines.append("Disallow:")
            else:
                lines.extend(f"{field}: {value}" for field, value in rules)
            blocks.append("\n".join(lines))

        text = "\n\n".join(blocks)
        if self._sitemaps:
            sitemap_lines = "\n".join(f"Sitemap: {u}" for u in self._sitemaps)
            text = f"{text}\n\n{sitemap_lines}" if text else sitemap_lines
        return text.strip() + "\n"


def allow_all(sitemap=None):
    """Convenience: a robots.txt that allows all crawlers everywhere."""
    r = RobotsTxt().add_group("*")
    if sitemap:
        r.add_sitemap(sitemap)
    return r.render()


def block_all():
    """Convenience: a robots.txt that blocks all crawlers from everything."""
    return RobotsTxt().add_group("*", disallow=["/"]).render()


def _main():
    import argparse

    parser = argparse.ArgumentParser(description="Generate a robots.txt file.")
    parser.add_argument(
        "--block-all", action="store_true", help="Block all crawlers from everything."
    )
    parser.add_argument("--disallow", action="append", default=[], help="Path to disallow (repeatable).")
    parser.add_argument("--allow", action="append", default=[], help="Path to allow (repeatable).")
    parser.add_argument("--sitemap", help="Sitemap URL to advertise.")
    parser.add_argument("-o", "--output", help="Write to this file instead of stdout.")
    args = parser.parse_args()

    if args.block_all:
        text = block_all()
    else:
        r = RobotsTxt().add_group("*", allow=args.allow, disallow=args.disallow)
        if args.sitemap:
            r.add_sitemap(args.sitemap)
        text = r.render()

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Wrote {args.output}")
    else:
        print(text, end="")


if __name__ == "__main__":
    _main()
