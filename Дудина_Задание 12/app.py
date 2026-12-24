from flask import Flask

from storage import load_bank
from flask import request
from storage import save_bank
from storage import account_from_dict
from SavingsAccount import SavingsAccount

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False

@app.get('/accounts')
def get_accounts():
    bank = load_bank()
    result = []
    for account in bank.accounts:
        result.append(account.to_dict())
    return result

@app.get('/accounts/<int:account_id>')
def get_account(account_id):
    bank = load_bank()
    account = bank.find_by_id(account_id)
    if account is None:
        return {'error': f'счет {account_id} не найден'}, 404
    return account.to_dict()

@app.post('/accounts')
def create_account():
    data = request.json
    try:
        account = account_from_dict(data)
    except ValueError as e:
        return {'error': str(e)}, 400
    account.id = None
    bank = load_bank()
    bank.open(account)
    save_bank(bank)
    return account.to_dict(), 201

@app.put('/accounts/<int:account_id>')
def replace_account(account_id):
    bank = load_bank()
    account = bank.find_by_id(account_id)

    if account is None:
        return {'error': f'счет {account_id} не найден'}, 404

    data = request.json

    
    try:
        new_account = account_from_dict(data)

        if isinstance(new_account, SavingsAccount):
            goal = data['goal']

            if not isinstance(goal, (int, float)):
                raise ValueError('цель должна быть числом')

            if goal < 0:
                raise ValueError('цель не может быть отрицательной')

            new_account.goal = goal

    except (ValueError, KeyError, TypeError) as e:
        return {'error': str(e)}, 400


    new_account.id = account_id

    position = bank.accounts.index(account)
    bank.accounts[position] = new_account

    save_bank(bank)

    return new_account.to_dict(), 200

@app.patch('/accounts/<int:account_id>')
def update_account(account_id):
    bank = load_bank()
    account = bank.find_by_id(account_id)

    if account is None:
        return {'error': f'счет {account_id} не найден'}, 404

    data = request.json

    if 'owner' in data:
        owner = data['owner']

        if not isinstance(owner, str) or not owner.strip():
            return {'error': 'имя владельца не может быть пустым'}, 400

    if 'goal' in data:
        if not isinstance(account, SavingsAccount):
            return {'error': 'цель есть только у накопительного счета'}, 400

        goal = data['goal']

        if not isinstance(goal, (int, float)):
            return {'error': 'цель должна быть числом'}, 400

        if goal < 0:
            return {'error': 'цель не может быть отрицательной'}, 400

    if 'owner' in data:
        account.owner = data['owner']

    if 'goal' in data:
        account.goal = data['goal']

    save_bank(bank)

    return account.to_dict(), 200

@app.delete('/accounts/<int:account_id>')
def delete_account(account_id):
    bank = load_bank()
    account = bank.find_by_id(account_id)

    if account is None:
        return {'error': f'счет {account_id} не найден'}, 404

    if account.balance != 0:
        return {'error': f'на счете остались деньги: {account.balance} руб.'}, 409

    bank.close(account)
    save_bank(bank)

    return '', 204

if __name__ == '__main__':
    app.run(debug=True)