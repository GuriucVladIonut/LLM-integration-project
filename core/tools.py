# app/tools.py

book_summaries_dict = {
    "1984": (
        "Romanul lui George Orwell descrie o societate distopică aflată sub controlul total al statului. "
        "Oamenii sunt supravegheați constant de „Big Brother”, iar gândirea liberă este considerată crimă. "
        "Winston Smith, personajul principal, încearcă să reziste acestui regim opresiv. "
        "Este o poveste despre libertate, adevăr și manipulare ideologică."
    ),
    "The Hobbit": (
        "Bilbo Baggins, un hobbit confortabil și fără aventuri, este luat prin surprindere atunci când este invitat într-o misiune "
        "de a recupera comoara piticilor păzită de dragonul Smaug. Pe parcursul călătoriei, el descoperă curajul și resursele interioare. "
        "Povestea este plină de creaturi fantastice, prietenii neașteptate și momente tensionate."
    ),
    "Fahrenheit 451": (
        "Într-o lume în care cărțile sunt interzise, pompierul Montag arde volumele până când devine curios în legătură cu cunoașterea. "
        "O poveste despre cenzură, manipulare și renașterea gândirii critice."
    ),
    "Pride and Prejudice": (
        "Elizabeth Bennet se confruntă cu prejudecățile sociale și conflictele de familie în timp ce învață despre dragoste și mândrie. "
        "O comedie socială despre moralitate și alegere personală în societatea engleză a secolului XIX."
    ),
    "To Kill a Mockingbird": (
        "Scout Finch crește într-un oraș din sudul SUA marcat de rasism și nedreptate. "
        "Tatăl său, Atticus, apără un bărbat de culoare acuzat pe nedrept. "
        "Un roman despre empatie, moralitate și copilărie."
    ),
    "Brave New World": (
        "Într-un viitor distopic, oamenii sunt condiționați genetic și mental pentru a accepta o societate artificial perfectă. "
        "Teme: control social, individualism și sacrificiul libertății pentru stabilitate."
    ),
    "The Great Gatsby": (
        "Gatsby este un milionar misterios obsedat de trecut și de o iubire pierdută. "
        "O analiză a visului american, a iluziilor și a superficialității sociale în anii '20."
    ),
    "Harry Potter and the Philosopher's Stone": (
        "Harry descoperă că este vrăjitor și intră la Hogwarts, o școală pentru magicieni. "
        "Începe o aventură plină de mister, prietenii și prima confruntare cu forțele răului."
    ),
    "Moby Dick": (
        "Căpitanul Ahab pornește într-o misiune obsesivă pentru a vâna balena albă care i-a distrus viața. "
        "Un roman clasic despre obsesie, destin și natura umană."
    ),
    "The Little Prince": (
        "Un prinț călătorește de pe o planetă pe alta, învățând lecții profunde despre viață, iubire și pierdere. "
        "O poveste poetică despre inocență și esențele simple ale existenței."
    )
}


def get_summary_by_title(title: str) -> str:
    """Returnează rezumatul complet al unei cărți dacă titlul exact este cunoscut."""
    summary = book_summaries_dict.get(title)
    if summary:
        return summary
    return "Nu am găsit un rezumat pentru titlul specificat."

# Exemplu de test
if __name__ == "__main__":
    title = "The Hobbit"
    print(f"📚 {title}:\n{get_summary_by_title(title)}")
