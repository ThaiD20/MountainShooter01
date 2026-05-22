import sys

import pygame

pygame.init()
print("Star")
window = pygame.display.set_mode((600, 480))
print("end")

print("loop")
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
