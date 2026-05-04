import shutil
from pathlib import Path


def copy_folder(src_path, dst_path=None):
    src = Path(src_path).resolve()

    if not src.is_dir():
        raise ValueError(f"Вихідна папка не знайдена: {src}")

    if dst_path is None:
        dst = src.parent / "dist"
    else:
        dst = Path(dst_path)

    dst.mkdir(parents=True, exist_ok=True)
    recurs_doc(src, dst)


def recurs_doc(src, dst):
    try:
        for item in src.iterdir():
            if item.is_dir():
                recurs_doc(item, dst)
            else:
                extension = item.suffix.lstrip(".").lower() if item.suffix else "no_extension"

                extension_folder = dst / extension
                extension_folder.mkdir(parents=True, exist_ok=True)

                new_file_path = extension_folder / item.name
                shutil.copy2(item, new_file_path)
                print(f"Скопійовано: {item} -> {new_file_path}")

    except PermissionError as e:
        print(f"Помилка доступу: {e}")
    except OSError as e:
        print(f"Помилка файлової системи: {e}")


def main():
    src = input("Введи шлях до вихідної папки (або натисни Enter): ")
    dst = input("Введи шлях до папки призначення (або Enter для dist): ")

    if dst.strip() == "":
        dst = None

    try:

        copy_folder(src, dst)
        print("Готово!")
    except ValueError as e:
        print(f"Помилка: {e}")
    


if __name__ == "__main__":
    main()