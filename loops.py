from curses import can_change_color
from turtle import title


loops = ['davis', 'wall', 'floor']
for loop in loops:
    print(f"{loop.title()}, the wall looks great")

    magicians = ['alice', 'david', 'carolona' ]
for magician in magicians:
    print(f"{magician.title()}, that was a great trick")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")

print( "Thank you, everyone, that was a great trick")