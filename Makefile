##
## EPITECH PROJECT, 2020
## makefile
## File description:
## 108
##

SRC	=	src/109.py

OBJ	=	$(SRC)

NAME =	109titration

all:
	cp --o $(OBJ) $(NAME)

clean:
	rm $(NAME)
	rm -f *.o
	rm -f *.c~
	rm -f *.~
	rm -f *.h~
	rm -f *.gcno
	rm -f *.gcda

fclean: clean

re: fclean
