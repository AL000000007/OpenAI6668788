import openai

# Konfigurācija - aizvietojiet ar savu atslēgu
openai.api_key = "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"

def generate_prompt(text):
    """Izveido strukturētu promptu AI modelim."""
    return f"Lūdzu, paskaidro šo tekstu vienkāršāk, it kā es būtu 10 gadus vecs bērns: {text}"

def get_ai_response(prompt):
    """Nosūta promptu OpenAI API un atgriež atbildi."""
    try:
        response = openai.Completion.create(
            model="gpt-3.5-turbo-instruct",  # atjaunināts modelis
            prompt=prompt,
            max_tokens=150,
            temperature=0.7,
        )
        return response.choices[0].text.strip()
    except Exception as e:
        # Ja nav API atslēgas vai cita kļūda, atgriež vienkāršotu demonstrācijas atbildi
        return f"[Kļūda: {e}]. Šeit būtu ģenerēta AI atbilde, bet nepieciešama derīga API atslēga."

def main():
    print("=== Teksta vienkāršotājs ===\n")
    user_input = input("Ievadi tekstu, kuru vēlies saprast vienkāršāk: ")

    # Piemērs, ja ievade ir tukša
    if not user_input.strip():
        user_input = "Kvantu mehānika ir fizikas nozare, kas pēta mikroskopisko daļiņu uzvedību."
        print("\nNetika ievadīts teksts, tāpēc tiks izmantots piemērs:")
        print(f"Ievade: {user_input}")

    prompt = generate_prompt(user_input)
    print("\n--- Notiek pieprasījums uz AI... ---")
    ai_response = get_ai_response(prompt)
    print("\n--- AI vienkāršotais teksts ---")
    print(ai_response)

    # Piemērs, ko ievadīju un kādu rezultātu saņēmu (ar derīgu API atslēgu)
    print("\n--- Piemērs (ja izmantoja iepriekš minēto ievadi) ---")
    print("Ievade: Kvantu mehānika ir fizikas nozare, kas pēta mikroskopisko daļiņu uzvedību.")
    print("Atbilde: Kvantu mehānika ir veids, kā zinātnieki pēta sīkas lietas, piemēram, atomus un elektronus, kas ir pārāk mazi, lai tos redzētu. Tā palīdz saprast, kā šīs sīkās daļiņas kustas un mijiedarbojas.")

if __name__ == "__main__":
    main()

"""
Analīze:
Šī programma ļauj lietotājam ievadīt tekstu, kuru pēc tam nosūta uz OpenAI API, lai saņemtu vienkāršotu skaidrojumu. Programma izmanto funkciju generate_prompt(), lai izveidotu strukturētu vaicājumu, un funkciju get_ai_response(), lai saņemtu atbildi. Izmantotais LLM ir OpenAI 'gpt-3.5-turbo-instruct' modelis. Programmu varētu uzlabot, pievienojot iespēju izvēlēties dažādus modeļus, kā arī nodrošinot kļūdu apstrādi un iespēju saglabāt atbildes failā.
"""