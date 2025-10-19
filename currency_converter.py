import requests

API_URL = "https://api.frankfurter.app/latest"

def convert_currency(amount, from_currency, to_currency):
    params = {"amount": amount, "from": from_currency, "to": to_currency}
    try:
        r = requests.get(API_URL, params=params, timeout=10)
        r.raise_for_status()
        data = r.json()

        
        if "rates" not in data or to_currency not in data["rates"]:
            print("Hatalı veya desteklenmeyen para birimi girdiniz.")
            return None

        result = data["rates"][to_currency]
        print(f"\n💱 {amount} {from_currency} = {result:.2f} {to_currency}")
        return result

    except requests.exceptions.RequestException as e:
        print("Ağ hatası veya API erişim hatası:", e)
        return None
    except ValueError:
        print("Beklenmeyen cevap alındı.")
        return None

def main():
    print("=== Real-Time Currency Converter ===")
    print("Örnek para birimleri: USD, EUR, GBP, JPY, TRY, CAD ...\n")

    try:
        amount = float(input("Miktar: ").strip())
    except ValueError:
        print("Geçerli bir sayı girin.")
        return

    from_currency = input("Kaynak para birimi (ör. USD): ").strip().upper()
    to_currency = input("Hedef para birimi (ör. TRY): ").strip().upper()

    convert_currency(amount, from_currency, to_currency)

if __name__ == "__main__":
    main()
