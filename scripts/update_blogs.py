
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RSS_URL = "https://railswithyashika.hashnode.dev/rss.xml"
README = Path("README.md")

START = "<!-- BLOG-POST-LIST:START -->"
END = "<!-- BLOG-POST-LIST:END -->"

def fetch_blogs():
    request = urllib.request.Request(
        RSS_URL,
        headers={"User-Agent": "GitHub-Actions-Blog-Updater"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        root = ET.fromstring(response.read())

    blogs = []

    for item in root.findall(".//item")[:10]:
        title = item.findtext("title")
        link = item.findtext("link")

        if title and link:
            blogs.append(f"- [{title.strip()}]({link.strip()})")

    return blogs


def update_readme():
    content = README.read_text(encoding="utf-8")

    if START not in content or END not in content:
        raise ValueError("Blog markers not found in README.md")

    blogs = fetch_blogs()

    blog_section = "\n".join(blogs) if blogs else "No published blogs found."

    updated = (
        content.split(START)[0]
        + START
        + "\n"
        + blog_section
        + "\n"
        + END
        + content.split(END, 1)[1]
    )

    README.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    update_readme()
    print("GitHub profile blogs updated!")
