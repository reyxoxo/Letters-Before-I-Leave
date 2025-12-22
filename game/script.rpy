# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define r = Character("Reah", color="#ff0000")
define m = Character("Mom", color="#0000ff")
define d = Character("Dad", color="#00ff00")



# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "... happy.png" to the images
    # directory.

    show ... happy
    "The room is cluttered with your belongings."
    "Where do you want to start?"

    menu:

        "Clean up the desk":
            jump clean_up
        "Look through your closet":
            jump closet
        "Go to the store":
            jump go_to_store

    # These display lines of dialogue.

    e "You've created a new Ren'Py game."

    e "Once you add a story, pictures, and music, you can release it to the world!"

    # This ends the game.

    return
