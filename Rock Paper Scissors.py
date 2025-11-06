import random
ask=int(input("Type '1' for rock, '2' for paper, and '3' for scissor: "))
characters=['rock','paper','scissor']
rock=(f"""
        _______
    ---'   ____)
          (_____)
          (_____)
          (____)
    ---.__(___)
""")
paper=(f"""
         _______
    ---'    ____)____
               ______)
              _______)
             _______)
    ---.__________)
""")
scissor=(f"""
       _______
    ---'   ____)____
              ______)
           __________)
          (____)
    ---.__(___)
""")


if ask==1:
    print(f'''
        _______
    ---'   ____)
          (_____)
          (_____)
          (____)
    ---.__(___)

      Your is rock
    ''')
    r=random.choice(characters)
    if r=='rock':
        print(f"""
          Mine is rock {rock}
          I agree for draw =>
           """)
    elif r=='paper':
        print(f"""
          Mine is paper {paper} 
          I win haha, I wish you good luck next times ;)
           """)
    elif r=='scissor':
        print(f"""
          Mine is scissor {scissor} 
          Wouuu you win this time , lets play again!
            """)
    else:
       print("Technical error, contact with Behruz")



elif ask==2:
    print(f'''
         _______
    ---'    ____)____
               ______)
              _______)
             _______)
    ---.__________)

    Your is paper
    ''')
    r=random.choice(characters)
    if r=='paper':
        print(f"""
          Mine is paper {paper} 
          I agree for draw =>
          """)
    elif r=='scissor':
        print(f"""
          Mine is scissor {scissor} 
          I win haha, I wish you good luck next times ;)
          """)
    elif r=='rock':
        print(f"""
          Mine is rock {rock} 
          Wouuu you win this time , lets play again!
          """)
    else:
        print("Technical error, contact with Behruz")
elif ask==3:
    print(f'''
       _______
    ---'   ____)____
              ______)
           __________)
          (____)
    ---.__(___)

    Your is scissor
    ''')
    r=random.choice(characters)
    if r=='rock':
        print(f"""
          Mine is rock {rock} 
          I win haha, I wish you good luck next times ;)
          """)
    elif r=='paper':
        print(f"""
          Mine is paper {paper} 
          Wouuu you win this time , lets play again!
        """)
    elif r=='scissor':
        print(f"""
          Mine is scissor {scissor} 
          I agree for draw =>
         """)
    else:
        print("Technical error, contact with Behruz")