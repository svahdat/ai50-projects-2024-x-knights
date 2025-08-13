from logic import *

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")

BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")

CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")

# Puzzle 0
# A says "I am both a knight and a knave."
knowledge0 = And(
    # هر کس یا شوالیه است یا دروغگو اما نه هر دو
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),

    # اگر A شوالیه است، گفته اش درست است => A هم شوالیه است و هم دروغگو
    Implication(AKnight, And(AKnight, AKnave)),

    # اگر A دروغگو است، گفته اش نادرست است => A نیست که هم شوالیه و هم دروغگو باشد
    Implication(AKnave, Not(And(AKnight, AKnave)))
)

# Puzzle 1
# A says "We are both knaves."
# B says nothing.
knowledge1 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),

    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),

    # اگر A شوالیه است، گفته اش درست است: هر دو دروغگو هستند
    Implication(AKnight, And(AKnave, BKnave)),

    # اگر A دروغگو است، گفته اش نادرست است: بنابراین هر دو دروغگو نیستند
    Implication(AKnave, Not(And(AKnave, BKnave)))
)

# Puzzle 2
# A says "We are the same kind."
# B says "We are of different kinds."
knowledge2 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),

    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),

    # اگر A شوالیه است، گفته اش درست است: یا هر دو شوالیه‌اند یا هر دو دروغگو
    Implication(AKnight, Or(And(AKnight, BKnight), And(AKnave, BKnave))),

    # اگر A دروغگو است، گفته اش نادرست است: پس آن دو از نوع‌های متفاوت هستند
    Implication(AKnave, Not(Or(And(AKnight, BKnight), And(AKnave, BKnave)))),

    # اگر B شوالیه است، گفته اش درست است: آن دو از نوع‌های مختلف هستند
    Implication(BKnight, Or(And(AKnight, BKnave), And(AKnave, BKnight))),

    # اگر B دروغگو است، گفته اش نادرست است: پس آن دو از یک نوع هستند
    Implication(BKnave, Not(Or(And(AKnight, BKnave), And(AKnave, BKnight))))
)

# Puzzle 3
# A says either "I am a knight." or "I am a knave.", but you don't know which.
# B says "A said 'I am a knave'."
# B says "C is a knave."
# C says "A is a knight."
knowledge3 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),

    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),

    Or(CKnight, CKnave),
    Not(And(CKnight, CKnave)),

    # A گفته یا "من شوالیه هستم" یا "من دروغگو هستم"
    # از آنجایی که نمی‌دانیم کدام، مدل زیر بیانگر این است که فقط یکی از این دو درست است
    # A نمی‌تواند هم شوالیه و هم دروغگو باشد
    # اینجا بیان می‌کنیم که A یا شوالیه است یا دروغگو (قبلاً گفتیم)، پس این حرف A در مورد خودش در واقع منطقی است

    # B می‌گوید: "A گفته 'من دروغگو هستم'"
    Implication(BKnight, Implication(AKnave, True)),  # یعنی اگر B شوالیه است، پس A گفته "من دروغگو هستم"
    Implication(BKnave, Not(Implication(AKnave, True))),

    # B می‌گوید: "C دروغگو است"
    Implication(BKnight, CKnave),
    Implication(BKnave, Not(CKnave)),

    # C می‌گوید: "A شوالیه است"
    Implication(CKnight, AKnight),
    Implication(CKnave, Not(AKnight))
)


def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3)
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if model_check(knowledge, symbol):
                    print(f"    {symbol}")


if __name__ == "__main__":
    main()
