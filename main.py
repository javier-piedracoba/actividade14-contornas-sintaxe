import requests


def get_daily_word():
    '''Obtener la palabra del día'''
    try:
        url = 'https://rae-api.com/api/daily'
        headers = {'Accept': 'application/json'}

        response = requests.get(url, headers=headers)
        response.raise_for_status()

        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f'Error: {e}')
        return None


# Ejemplo de uso
if __name__ == '__main__':
    result = get_daily_word()

    if result and result.get('ok'):
        word_data = result['data']
        print(f'Palabra del día: {word_data['word']}')
    else:
        print('No se pudo obtener la palabra del día')
