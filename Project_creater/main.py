from tkinter import filedialog
import tkinter as tk
import os
import pygame
pygame.init()

root = tk.Tk()
root.withdraw()

WIN_SIZE = (400, 200)
WIN = pygame.display.set_mode(WIN_SIZE)
pygame.display.set_caption("Create New Project")
bg_color = (38,61,66)

class Button:
	def __init__(self, x, y, text, bg=(255,255,255), fg=(0,0,0), size=20, font="freesansbold.ttf"):
		self.bg, self.fg= bg, fg
		self.font = pygame.font.Font(font, size)
		self.text = self.font.render(text, True, fg)
		self.rect = self.text.get_rect()
		self.rect.x, self.rect.y = x, y

	def draw(self, screen):
		pygame.draw.rect(screen, self.bg, self.rect)
		screen.blit(self.text, self.rect)

def create_new_file(filename, directory):
	path = f"{directory}\\{filename}"
	os.makedirs(path)
	for i in ["animations", "audio", "images"]:os.makedirs(f"{path}\\data\\{i}")
	with open("template_engine.txt", 'r') as template:
		with open(f"{path}\\data\\engine.py", 'w') as f:
			f.writelines(template.readlines())
			f.close()
		template.close()
	with open(f"{path}\\data\\frame_durations.txt", 'w') as f:f.close()
	with open("template_main.txt", 'r') as template:
		with open(f"{path}\\main.py", 'w') as f:
			f.writelines(template.readlines())
			f.close()
		template.close()

def create_new_project():
	select_folder = Button(260, 25, "Select Folder")
	create_button = Button(170, 140, "Create")
	folder = filename = ''
	font = pygame.font.Font("freesansbold.ttf", 30)
	text = font.render(folder, True, (0,0,0))
	textbox_rect = pygame.Rect((10, 60, 240, 30))
	textbox_selected = False
	alphanums = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890_"
	run = True
	while run:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:run = False
			
			elif event.type == pygame.KEYDOWN:
				if event.key == pygame.K_ESCAPE:run = False
				if textbox_selected:
					if event.key == pygame.K_SPACE: filename += ' '
					elif event.key == pygame.K_BACKSPACE: filename = filename[:-1]
					elif event.unicode in alphanums:filename += event.unicode

			elif event.type == pygame.MOUSEBUTTONDOWN:
				pos = pygame.mouse.get_pos()
				if select_folder.rect.collidepoint(pos):
					folder = filedialog.askdirectory()
					text = font.render(folder, True, (0,0,0))
					rect = text.get_rect()
					if rect.width > 240:rect.x = rect.x - (rect.width - 245)
					else: rect.x = 10
					rect.y = 20
				if create_button.rect.collidepoint(pos):
					if os.path.exists(folder) and filename:
						run = False
						create_new_file(filename, folder)
				if textbox_rect.collidepoint(pos):textbox_selected = True
				else:textbox_selected = False
		
		WIN.fill(bg_color)

		select_folder.draw(WIN)
		create_button.draw(WIN)

		pygame.draw.rect(WIN, (255,255,255), (10, 20, 240, 30))
		if os.path.exists(folder):WIN.blit(text, rect)

		pygame.draw.rect(WIN, bg_color, (0, 20, 10, 30))
		if textbox_selected or filename:pygame.draw.rect(WIN, (255,255,255), textbox_rect)
		else:
			pygame.draw.rect(WIN, (100,100,100), textbox_rect)
			WIN.blit(font.render("Enter Filename", True, (255,255,255)), (10, 60))
		filename_text = font.render(filename, True, (0,0,0))
		WIN.blit(filename_text, textbox_rect)
		pygame.display.update()

create_new_project()
pygame.quit()