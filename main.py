import requests
import plotly.express as px


def get_language_choice():
    languages = ['Python', 'TypeScript', 'JavaScript', 'Cpp', 'Go', 'Java',
                 'Rust', 'HTML', 'Shell', 'Markdown', 'C', 'Jupyter Notebook',
                 'Csharp', 'Dockerfile', 'Dart', 'PHP', 'Ruby', 'Swift',
                 'Kotlin']

    print("Choose the number of your favourite language!")
    for idx, word in enumerate(languages, 1):
        print(f"{idx} - {word}")

    while True:
        num = int(input('Print here (only number): '))
        if num not in range(1, len(languages) + 1):
            print("Wrong answer! Try again!")
            continue
        lang = languages[num - 1].lower()
        print("Successfully done!")
        return lang


def get_github_data(lang):
    url = "https://api.github.com/search/repositories"
    url += f"?q=language:{lang}+sort:stars+stars:>10000"
    headers = {"Accept": "application/vnd.github.v3+json"}

    r = requests.get(url, headers=headers)
    print(f"Status code: {r.status_code}")
    response_dict = r.json()
    print(f"Complete results: {not response_dict['incomplete_results']}")

    return response_dict['items']


def prepare_chart_data(repo_dicts):
    repo_links, stars, hover_texts = [], [], []

    for repo_dict in repo_dicts:
        repo_name = repo_dict['name']
        repo_url = repo_dict['html_url']
        repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
        repo_links.append(repo_link)
        stars.append(repo_dict['stargazers_count'])

        owner = repo_dict['owner']['login']
        description = repo_dict['description']
        hover_text = f"{owner}<br />{description}"
        hover_texts.append(hover_text)

    return repo_links, stars, hover_texts


def create_visualization(lang, repo_links, stars, hover_texts):
    """Создание визуализации."""
    title = f"Most-Starred {lang.title()} Projects on GitHub"
    labels = {'x': 'Repository', 'y': 'Stars'}

    fig = px.bar(x=repo_links,
                 y=stars,
                 title=title,
                 labels=labels,
                 hover_name=hover_texts)

    fig.update_layout(title_font_size=28,
                      xaxis_title_font_size=20,
                      yaxis_title_font_size=20)

    fig.update_traces(marker_color='SteelBlue',
                      marker_opacity=0.6,
                      hoverlabel=dict(
                          bgcolor='gold',
                          font_size=14,
                          font_family="Arial"))

    return fig


def main():
    # Получение выбора языка
    lang = get_language_choice()

    # Получение данных из GitHub
    repo_dicts = get_github_data(lang)

    # Подготовка данных для графика
    repo_links, stars, hover_texts = prepare_chart_data(repo_dicts)

    # Создание и отображение графика
    fig = create_visualization(lang, repo_links, stars, hover_texts)
    fig.show()


if __name__ == "__main__":
    main()
