from http import HTTPStatus

from schema import UserPublic


def test_read_users(client, user, token):

    userschema = UserPublic.model_validate(user).model_dump()
    response = client.get(
        '/users/', headers={'Authorization': f'Bearer {token}'}
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': [userschema]}


def test_update_user(client, user, token):

    response = client.put(
        f'/users/{user.id}',
        headers={'Authorization': f'Bearer {token}'},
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


def test_update_integrity_error(client, user, token):
    # Inserrirndo registro para conflito
    client.post(
        '/users',
        headers={'Authorization': f'Bearer {token}'},
        json={
            'username': 'erivanalves',
            'password': '1234',
            'email': 'erivan@vastsoft.com.br',
        },
    )

    response = client.put(
        f'/users/{user.id}',
        headers={'Authorization': f'Bearer {token}'},
        json={
            'username': 'erivanalves',
            'password': '1234',
            'email': 'erivan@vastsoft.com.br',
        },
    )
    assert response.status_code == HTTPStatus.CONFLICT
    assert response.json() == {'detail': 'Usuário ou Email já cadastrado'}


# def test_update_user_not_found(client, token):
#    response = client.put(
#        '/users/0',
#        headers={'Authorization': f'Bearer {token}'},
#        json={
#            'username': 'Erivan',
#            'email': 'erivan@example.com',
#            'password': '1234secret',
#        },
#    )
#    assert response.status_code == HTTPStatus.NOT_FOUND
#    assert response.json() == {'detail': 'Usuário não existe!'}


def test_delete_user(client, user, token):
    response = client.delete(
        f'/users/{user.id}',
        headers={'Authorization': f'Bearer {token}'},
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Usuário deletado com sucesso!'}


def test_delete_user_with_wrong_user(client, other_user, token):
    response = client.delete(
        f'/users/{other_user.id}',
        headers={'Authorization': f'Bearer {token}'},
    )

    assert response.status_code == HTTPStatus.FORBIDDEN
    assert response.json() == {'detail': 'Você não tem permissão'}


def test_update_user_with_wrong_user(client, other_user, token):
    response = client.put(
        f'/users/{other_user.id}',
        headers={'Authorization': f'Bearer {token}'},
        json={
            'username': 'bob',
            'email': 'bob@example.com',
            'password': 'mynewpassword',
        },
    )

    assert response.status_code == HTTPStatus.FORBIDDEN
    assert response.json() == {'detail': 'Você não tem permissão'}
