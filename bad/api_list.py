from pathlib import Path

import click
import requests

def cmd_api_client(username):
    try:
        r = requests.get('http://127.0.1.1:5000/api/post/{}'.format(username), timeout=5)
        if r.status_code != 200:
            click.echo('Some error ocurred. Status Code: {}'.format(r.status_code))
            print(r.text)
            return False
        print(r.text)
    except requests.exceptions.RequestException as e:
        click.echo('Request failed: {}'.format(e))
        return False


if __name__ == '__main__':
    cmd_api_client()
