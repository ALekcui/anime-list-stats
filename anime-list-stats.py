import sys


def Bad_parameters(err: str = "") -> None:
    print("Bad parametrs error")
    if err != "":
        print(err)
    print("Use the -help parameter to see the program instructions.")
    sys.exit()


def usr_help() -> None:
    supported_languages = {
        "RU": (
            "Эта программа создана для небольшого анализа и формирования сводки данных на основании списка аниме с сайта Shikimori.",
            "Для получения списка нужно зайти на сайт, перейти в Профиль → Настройки → Список аниме и манги → Экспортировать список и нажать JSON в разделе 'ЭКСПОРТ АНИМЕ'.",
            "Затем, запуская скрипт, укажите путь к скачанному файлу в первом параметре или просто поместите его в одну папку со скриптом, чтобы получить сводку.",
        ),
        "ENG": (
            "This program is designed for a brief analysis and summary generation based on an anime list from Shikimori.",
            "To get the list, go to the website, navigate to Profile → Settings → Anime and manga list → Export list, and click JSON under 'ANIME EXPORT'.",
            "Then, when running the script, specify the path to the downloaded file as the first argument or simply place it in the same folder as the script to get your summary.",
        ),
    }

    print(
        "Please select a language from supported languages (RU default) ↓\n",
        ", ".join(language for language in supported_languages),
    )

    selected_lang = input(" : ").strip()

    for line in supported_languages.get(selected_lang, supported_languages["RU"]):
        print(line)


try:
    if sys.argv[1] in ("-help", "--help", "-h"):
        usr_help()
        sys.exit(0)
except IndexError:
    Bad_parameters("No parameters where found")

try:
    path = sys.argv[1]
    try:
        with open(path, mode="r", encoding="utf-8") as file:
            anime_list_raw = file
    except FileNotFoundError:
        Bad_parameters("File not found")
except IndexError:
    Bad_parameters("No parameters where found")
