import requests
import pytest


def test_status_code():
    """Проверка, что статус код равен 200."""
    lang = "python"
    url = "https://api.github.com/search/repositories"
    url += f"?q=language:{lang}+sort:stars+stars:>10000"
    headers = {"Accept": "application/vnd.github.v3+json"}

    r = requests.get(url, headers=headers)
    assert r.status_code == 200


def test_incomplete_results():
    """Проверка, что результаты полные (not incomplete)."""
    lang = "python"
    url = "https://api.github.com/search/repositories"
    url += f"?q=language:{lang}+sort:stars+stars:>10000"
    headers = {"Accept": "application/vnd.github.v3+json"}

    r = requests.get(url, headers=headers)
    response_dict = r.json()
    assert response_dict['incomplete_results'] == False


def test_items_count():
    """Проверка, что возвращается ожидаемое количество элементов."""
    lang = "python"
    url = "https://api.github.com/search/repositories"
    url += f"?q=language:{lang}+sort:stars+stars:>10000"
    headers = {"Accept": "application/vnd.github.v3+json"}

    r = requests.get(url, headers=headers)
    response_dict = r.json()

    # Проверяем, что возвращается хотя бы 10 репозиториев
    assert len(response_dict['items']) >= 10

    # Проверяем, что возвращается не более 30 репозиториев
    # (по умолчанию GitHub API возвращает до 30 элементов)
    assert len(response_dict['items']) <= 30


def test_total_repositories():
    """Проверка, что общее количество репозиториев превышает порог."""
    lang = "python"
    url = "https://api.github.com/search/repositories"
    url += f"?q=language:{lang}+sort:stars+stars:>10000"
    headers = {"Accept": "application/vnd.github.v3+json"}

    r = requests.get(url, headers=headers)
    response_dict = r.json()

    # Проверяем, что общее количество найденных репозиториев превышает 50
    assert response_dict['total_count'] > 50


def test_repository_structure():
    """Проверка структуры возвращаемых данных."""
    lang = "python"
    url = "https://api.github.com/search/repositories"
    url += f"?q=language:{lang}+sort:stars+stars:>10000"
    headers = {"Accept": "application/vnd.github.v3+json"}

    r = requests.get(url, headers=headers)
    response_dict = r.json()

    # Проверяем наличие обязательных полей
    assert 'total_count' in response_dict
    assert 'incomplete_results' in response_dict
    assert 'items' in response_dict

    # Проверяем структуру первого репозитория
    if response_dict['items']:
        repo = response_dict['items'][0]
        assert 'name' in repo
        assert 'html_url' in repo
        assert 'stargazers_count' in repo
        assert 'owner' in repo
        assert 'login' in repo['owner']
        assert 'description' in repo


def test_stars_threshold():
    """Проверка, что у всех репозиториев более 10000 звезд."""
    lang = "python"
    url = "https://api.github.com/search/repositories"
    url += f"?q=language:{lang}+sort:stars+stars:>10000"
    headers = {"Accept": "application/vnd.github.v3+json"}

    r = requests.get(url, headers=headers)
    response_dict = r.json()

    # Проверяем, что у всех возвращенных репозиториев > 10000 звезд
    for repo in response_dict['items']:
        assert repo['stargazers_count'] > 10000


def test_language_filter():
    """Проверка, что все репозитории соответствуют указанному языку."""
    lang = "python"
    url = "https://api.github.com/search/repositories"
    url += f"?q=language:{lang}+sort:stars+stars:>10000"
    headers = {"Accept": "application/vnd.github.v3+json"}

    r = requests.get(url, headers=headers)
    response_dict = r.json()

    # Проверяем, что язык всех репозиториев - Python
    for repo in response_dict['items']:
        assert repo['language'].lower() == 'python'


if __name__ == "__main__":
    pytest.main()
