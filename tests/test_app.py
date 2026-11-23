from http import HTTPStatus

from schema import UserPublic


def test_root_deve_retornar_ola_mundo(client):

    response = client.get('/')
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Olá mundo'}


def test_read_users(client):
    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': []}


def test_read_users_with_user(client, user):

    userschema = UserPublic.model_validate(user).model_dump()
    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': [userschema]}


def test_update_user(client, user):

    response = client.put(
        f'/users/{user.id}',
        json={
            'username': 'Erivan',
            'email': 'erivan@example.com',
            'password': '1234secret',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'Erivan',
        'email': 'erivan@example.com',
        'id': 1,
    }


def test_update_user_conflit(client, user):
    # Inserrirndo registro para conflito
    client.post(
        '/users',
        json={
            'username': 'erivanalves',
            'password': '1234',
            'email': 'erivan@vastsoft.com.br',
        },
    )

    response = client.put(
        f'/users/{user.id}',
        json={
            'username': 'erivanalves',
            'password': '1234',
            'email': 'erivan@vastsoft.com.br',
        },
    )
    assert response.status_code == HTTPStatus.CONFLICT
    assert response.json() == {'detail': 'Usuário ou Email já cadastrado'}


def test_update_user_not_found(client):
    response = client.put(
        '/users/0',
        json={
            'username': 'Erivan',
            'email': 'erivan@example.com',
            'password': '1234secret',
        },
    )
    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Usuário não existe!'}


def test_delete_user(client, user):
    response = client.delete('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Usuário deletado com sucesso!'}


def test_delete_user_not_found(client):
    response = client.delete('/users/0')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Usuário não encontrado'}
