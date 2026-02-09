from dotenv import load_dotenv
import requests
import os
import argparse


def get_exchange_rates(api_key, base_currency):
    url = f'https://v6.exchangerate-api.com/v6/{api_key}/latest/{base_currency}'
    response = requests.get(url)
    response.raise_for_status()
    exchange_rates = response.json()['conversion_rates']
    return exchange_rates


def convert_amount(cash, exchange_rates, target_currency):
    target_rate = exchange_rates[target_currency.upper()]
    print(f'курс обмена: {target_rate}')
    return cash * target_rate


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    parser = argparse.ArgumentParser(description='Videos to images')
    parser.add_argument('--base', type=str, help='base currency', default='RU')
    parser.add_argument('--target', type=str, help='target currency', default='USD')
    parser.add_argument('--amount', type=float, help='amount currency', default=1000)
    args = parser.parse_args()

    try:
        exchange_rates = get_exchange_rates(api_key, args.base)
        print(f'Конвертированная сумма: {convert_amount(args.amount, exchange_rates, args.target)} {args.target}')
    except (TypeError, ValueError, KeyError):
        print('Проверьте введённые вами данные')
    except requests.exceptions.HTTPError:
        print('Проверьте ссылку')

        
if __name__ == '__main__':
    main()
