# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show eileen happy

    # These display lines of dialogue.

    e "You've created a new Ren'Py game."

    e "Once you add a story, pictures, and music, you can release it to the world!"

    hide eileen happy
    show eileen sad

    e "WAAAAHHHH"

    menu: 
        "Hug them":
            jump hug
        
        "Run away crying":
            jump runaway

    label hug: 
        hide eileen sad
        show eileen open arms 
        e "COME HERE GUYS WAAAH"
        e "I NEED A HUG"
        return

    label runaway: 
        hide eileen sad 
        show eileen scared 
        e "You guys-"
        e "You aren't real!"
        e "Real friends wouldnt do that!"
        hide eileen scared
        show eileen running 
        e "Catch me if you can losers!"
        "Eileen ran away."

    # This ends the game.

    return
