import os
import shutil

# Configuration
WIKI_ROOT = "."
METRIC_ROOT = os.path.join(WIKI_ROOT, "regression_metrics", "by_app")
RESULTS_ROOT = "results/by_app"  # path in main repo
GITHUB_USER = "jkbk2004"
GITHUB_REPO = "ufs-wm-metrics"
GITHUB_BRANCH = "main"

INDEX_FILE = os.path.join(WIKI_ROOT, "Regression-Metrics-by-App.md")
SIDEBAR_FILE = os.path.join(WIKI_ROOT, "_Sidebar.md")

def flatten_name(*parts):
    return "-".join(parts).replace(".md", "")

def generate_metric_page(metric, app, compiler):
    image_dir = os.path.join(RESULTS_ROOT, metric, app, compiler)
    flat_name = flatten_name(metric, app, compiler)
    md_path = os.path.join(WIKI_ROOT, f"{flat_name}.md")

    with open(md_path, "w") as f:
        f.write(f"# {compiler.upper()} {metric.capitalize()} Results for {app.upper()}\n\n")
        if os.path.exists(image_dir):
            for img in sorted(os.listdir(image_dir)):
                if img.endswith(".png"):
                    raw_url = f"https://github.com/{GITHUB_USER}/{GITHUB_REPO}/raw/{GITHUB_BRANCH}/{image_dir}/{img}"
                    f.write(f"![]({raw_url})\n\n")
        else:
            f.write("_No images found in main repo path._\n")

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
                flat_name = flatten_name(metric, app, compiler)
                lines.append(f"  - [{compiler.upper()}]({flat_name})")
            lines.append("")  # spacing

    with open(INDEX_FILE, "w") as f:
        f.write("\n".join(lines))

def flatten_existing_wiki_pages(root_folder):
    flattened = []
    for metric in ["walltime", "memsize"]:
        metric_dir = os.path.join(root_folder, metric)
        if not os.path.exists(metric_dir):
            continue

        for app in sorted(os.listdir(metric_dir)):
            app_path = os.path.join(metric_dir, app)
            if not os.path.isdir(app_path):
                continue

            for file in sorted(os.listdir(app_path)):
                if file.endswith(".md"):
                    compiler = file.replace(".md", "")
                    src = os.path.join(app_path, file)
                    dst_name = flatten_name(metric, app, compiler) + ".md"
                    dst = os.path.join(root_folder, dst_name)
                    shutil.copyfile(src, dst)
                    flattened.append((compiler.upper(), dst_name))
    return flattened

def generate_sidebar():
    lines = [
        "## 🏠 Home",
        "- [UFS-WM Metrics Wiki](Home)",
        "",
        "## 📊 Regression Metrics",
        "- [Index by App](Regression-Metrics-by-App)",
        ""
    ]

    for metric in ["walltime", "memsize"]:
        lines.append(f"### {metric.upper()}")
        metric_dir = os.path.join(WIKI_ROOT, metric)
        if not os.path.exists(metric_dir):
            continue

        for app in sorted(os.listdir(metric_dir)):
            app_path = os.path.join(metric_dir, app)
            if not os.path.isdir(app_path):
                continue

            lines.append(f"- **{app.upper()}**")
            for file in sorted(os.listdir(app_path)):
                if file.endswith(".md"):
                    compiler = file.replace(".md", "")
                    flat_name = flatten_name(metric, app, compiler)
                    lines.append(f"  - [{compiler.upper()}]({flat_name})")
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
    flatten_existing_wiki_pages(WIKI_ROOT)
    generate_index()
    generate_sidebar()

if __name__ == "__main__":
    main()
