import os

# Run from wiki repo root
WIKI_ROOT = "."
METRIC_ROOT = os.path.join(WIKI_ROOT, "regression_metrics", "by_app")
INDEX_FILE = os.path.join(WIKI_ROOT, "Regression-Metrics-by-App.md")
SIDEBAR_FILE = os.path.join(WIKI_ROOT, "_Sidebar.md")

def generate_metric_page(metric, app, compiler):
    image_dir = os.path.join(METRIC_ROOT, metric, app, compiler)
    md_path = os.path.join(WIKI_ROOT, metric, app, f"{compiler}.md")
    os.makedirs(os.path.dirname(md_path), exist_ok=True)

    with open(md_path, "w") as f:
        f.write(f"# {compiler.upper()} {metric.capitalize()} Results for {app.upper()}\n\n")
        for img in sorted(os.listdir(image_dir)):
            if img.endswith(".png"):
                # Correct relative path from .md file to image
                rel_path = os.path.relpath(
                    os.path.join(image_dir, img),
                    os.path.join(WIKI_ROOT, metric, app, compiler + ".md")
                )
                #rel_path = os.path.relpath(os.path.join(image_dir, img), os.path.join(WIKI_ROOT, metric, app))
                f.write(f"![]({rel_path.replace(os.sep, '/')})\n\n")

def generate_index():
    lines = [
        "## 🧮 Regression Metrics by App\n",
        "This page summarizes performance metrics collected across commits, machines, and compilers.\n",
        "---\n"
    ]

    for metric in sorted(os.listdir(METRIC_ROOT)):
        lines.append(f"### 📊 {metric.capitalize()} Results\n")
        lines.append("Organized by app and compiler:\n")

        metric_path = os.path.join(METRIC_ROOT, metric)
        for app in sorted(os.listdir(metric_path)):
            lines.append(f"- **{app.upper()}**")
            app_path = os.path.join(metric_path, app)
            for compiler in sorted(os.listdir(app_path)):
                page_path = f"{metric}/{app}/{compiler}.md"
                lines.append(f"  - [{compiler.upper()}]({page_path})")
            lines.append("")  # spacing

    with open(INDEX_FILE, "w") as f:
        f.write("\n".join(lines))

def generate_sidebar():
    lines = [
        "## 🏠 Home",
        "- [UFS-WM Metrics Wiki](Home)",
        "",
        "## 📊 Regression Metrics",
        "- [Index by App](Regression-Metrics-by-App.md)",
        ""
    ]

    for metric in ["walltime", "memsize"]:
        metric_dir = os.path.join(WIKI_ROOT, metric)
        if not os.path.exists(metric_dir):
            continue

        lines.append(f"### {metric.upper()}")
        for app in sorted(os.listdir(metric_dir)):
            app_path = os.path.join(metric_dir, app)
            if not os.path.isdir(app_path):
                continue

            lines.append(f"- **{app.upper()}**")
            for file in sorted(os.listdir(app_path)):
                if file.endswith(".md"):
                    compiler = file.replace(".md", "")
                    page_path = f"{metric}/{app}/{file}"
                    lines.append(f"  - [{compiler.upper()}]({page_path})")
            lines.append("")  # spacing

    with open(SIDEBAR_FILE, "w") as f:
        f.write("\n".join(lines))

def main():
    if not os.path.exists(METRIC_ROOT):
        raise FileNotFoundError(f"Expected directory not found: {METRIC_ROOT}. Are you running from the wiki repo root?")
    for metric in os.listdir(METRIC_ROOT):
        for app in os.listdir(os.path.join(METRIC_ROOT, metric)):
            for compiler in os.listdir(os.path.join(METRIC_ROOT, metric, app)):
                generate_metric_page(metric, app, compiler)
    generate_index()
    generate_sidebar()

if __name__ == "__main__":
    main()
