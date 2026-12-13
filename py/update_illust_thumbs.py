from concurrent.futures import ProcessPoolExecutor, as_completed
import multiprocessing
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ILLUST_DIR = ROOT / "illusts"
THUMB_DIR = ILLUST_DIR / "s"
MAX_SIZE = (480, 480)


def numeric_pngs():
    files = []
    for path in ILLUST_DIR.glob("*.png"):
        try:
            num = int(path.stem)
        except ValueError:
            continue
        files.append((num, path))
    return sorted(files)


def prepare_image(image):
    if image.mode in ("RGB", "RGBA"):
        return image.copy()
    if "A" in image.getbands() or "transparency" in image.info:
        return image.convert("RGBA")
    return image.convert("RGB")


def make_thumbnail(task):
    num, source_name, existed = task
    source = Path(source_name)
    target = THUMB_DIR / f"{num}.webp"
    tmp = THUMB_DIR / f"{num}.tmp.webp"
    try:
        with Image.open(source) as original:
            image = prepare_image(original)
            image.thumbnail(MAX_SIZE, Image.Resampling.LANCZOS)
            image.save(tmp, format="WEBP", quality=80, method=4)
        tmp.replace(target)
        return (num, "updated" if existed else "created", "")
    except Exception as error:
        try:
            tmp.unlink()
        except FileNotFoundError:
            pass
        return (num, "failed", str(error))


def main():
    if not ILLUST_DIR.is_dir():
        raise SystemExit("illusts/ がありません")
    THUMB_DIR.mkdir(exist_ok=True)
    for tmp in THUMB_DIR.glob("*.tmp.webp"):
        tmp.unlink()

    tasks = []
    skipped = 0
    for num, source in numeric_pngs():
        target = THUMB_DIR / f"{num}.webp"
        existed = target.exists()
        if existed and target.stat().st_mtime >= source.stat().st_mtime:
            skipped += 1
        else:
            tasks.append((num, str(source), existed))

    counts = {"created": 0, "updated": 0, "failed": 0}
    workers = min(4, multiprocessing.cpu_count() or 1)
    with ProcessPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(make_thumbnail, task) for task in tasks]
        for future in as_completed(futures):
            num, status, error = future.result()
            counts[status] += 1
            if error:
                print(f"{num}: {error}")

    total_size = sum(path.stat().st_size for path in THUMB_DIR.glob("*.webp"))
    print(
        f"created: {counts['created']}, updated: {counts['updated']}, "
        f"skipped: {skipped}, failed: {counts['failed']}, total: {total_size} bytes"
    )


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
