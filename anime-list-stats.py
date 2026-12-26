import json
import sys
from pathlib import Path


# function that tells user smth is off and says that u can use --help parametr
def Bad_parameters(err: str | None = None) -> None:
    if err:
        print(err)
    else:
        print("Something went wrong")
    print("Use the -help parameter to see the program instructions.")
    sys.exit()


# User help function that tells the user about the program for some reason, like the user downloaded it and used the script acidentally xd
# and some instructions also on how to use the script
def usr_help() -> None:
    supported_languages = {
        "RU": (
            "Эта программа создана для небольшого анализа и формирования сводки данных на основании списка аниме с сайта Shikimori.",
            "Для получения списка нужно зайти на сайт, перейти в Профиль → Настройки → Список аниме и манги → Экспортировать список и нажать JSON в разделе 'ЭКСПОРТ АНИМЕ'.",
            "Затем, запуская скрипт, укажите путь к скачанному файлу первым аргументом, поместите его в одну папку со скриптом или оставьте в папке «Загрузки», чтобы получить сводку.",
        ),
        "ENG": (
            "This program is designed for a brief analysis and summary generation based on an anime list from Shikimori.",
            "To get the list, go to the website, navigate to Profile → Settings → Anime and manga list → Export list, and click JSON under 'ANIME EXPORT'.",
            "Then, when running the script, specify the path to the downloaded file as the first argument, place it in the same folder as the script, or leave it in your Downloads folder to get your summary.",
        ),
    }

    print(
        "Please select a language from supported languages (ENG default) ↓\n",
        ", ".join(language for language in supported_languages),
    )

    selected_lang = input(" : ").strip()

    for line in supported_languages.get(selected_lang, supported_languages["ENG"]):
        print(line)


if len(sys.argv) > 1 and sys.argv[1] in ("-h", "-help", "--help"):
    usr_help()


def open_list(path: Path) -> list:
    with open(path, mode="r", encoding="utf-8") as raw:
        return raw.readlines()


def get_path() -> Path:

    if len(sys.argv) > 1 and sys.argv[1] not in ("-h", "-help", "--help"):
        return Path(sys.argv[1])

    parent_path = Path(__file__).parent
    files = list(parent_path.glob("*_animes.json"))

    if not files:
        downloads_dir = Path.home() / "Downloads"
        if not downloads_dir.exists():
            downloads_dir = Path.home() / "Загрузки"
        files = list(downloads_dir.glob("*_animes.json"))

        if not files:
            Bad_parameters("File not found anywhere")

    return files[0]


def make_summary() -> None: ...


def main() -> None: ...


# open_list(get_path())


if __name__ == "__main__":
    main()


# try:
#     if sys.argv[1] in ("-help", "--help", "-h"):
#         usr_help()
#         sys.exit(0)
#
#     path = sys.argv[1]
#     try:
#         with open(path, mode="r", encoding="utf-8") as file:
#             anime_list_raw = file
#     except FileNotFoundError:
#         Bad_parameters("File not found")
#
# except IndexError:
#     Bad_parameters("No parameters where found")
