#Origami Fortune Teller

colorchosen = input("Choose a color to reveal your fortune. Please choose Red, Green, Blue, or Yellow: ")
if (colorchosen == "Red") or (colorchosen) == "Green" or (colorchosen) == "Blue" or (colorchosen) == "Yellow":
      if colorchosen == "Red":
          red_ = int(input("Choose 1 or 2: "))
          if (red_ == 1) or (red_ == 2) :
              if red_ == 1:
                  print("Fortune: You will live a long and healthy life.")
              else:
                  print("Fortune: You will end this semester with a 4.0 GPA.")
          else:
              print("Try again. You must input 1 or 2.")

      elif colorchosen == "Green":
          green_ = int(input("Choose 3 or 4: "))
          if (green_ == 3) or (green_ == 4):
                if green_ == 3:
                    print("Fortune: You will win the lottery soon.")
                else:
                    print("Fortune: Your career will make you wealthy.")
          else:
                  print("Try again. You must input 3 or 4.")

      elif colorchosen == "Blue":
          blue_ = int(input("Choose 5 or 6: "))
          if (blue_ == 5) or (blue_ == 6):
              if blue_ == 5:
                  print("Fortune: You will get a lover in the next 5 months.")
              else:
                  print("Fortune: You will win a free vacation to the Caribbean tomorrow.")
          else:
              print("Try again. You must input 5 or 6")

      else:
          yellow_ = int(input("Choose 7 or 8: "))
          if (yellow_ == 7) or (yellow_ == 8):
              if yellow_ == 7:
                  print("Fortune: You will have hiccups for 24 hours, starting now.")
              else:
                  print("Fortune: You should dye your hair. It will open more opportunities for you.")
          else:
              print("Try again. You must input 7 or 8.")

else:
      print("Try again. You must input Red, Green, Blue, or Yellow.")
