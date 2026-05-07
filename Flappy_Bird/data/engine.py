import pygame
pygame.init()

def load_map(file):
	with open(file, 'r') as f:
		map_str = f.read().split('\n')
		a = [[] for i in range(len(map_str))]
		for i in range(len(map_str)):
			b = list(map_str[i])
			for j in b:a[i].append(int(j))
		game_map = a[:]
		f.close()
	return game_map

def load_image(filename, colorkey=-1, return_rect=False, xflip=False, yflip=False):
	filename = "D:\\Programming\\Python\\Flappy_Bird\\data\\images\\" + filename
	filename += '.png' if not '.' in filename else ''
	image = pygame.image.load(filename).convert()
	image.set_colorkey(colorkey)
	if xflip or yflip:image = pygame.transform.flip(image, xflip, yflip)
	if return_rect:
		rect = image.get_rect()
		return rect, image
	else: return image

class Entity:
	def __init__(self, rect, image=None, action=""):
		if isinstance(rect, pygame.Rect):self.rect = rect
		else:self.rect = pygame.Rect(rect[0],rect[1],rect[2],rect[3])
		if image:self.image = image
		self.animation_frames = {}
		self.animation_database = {}
		self.animation_action = action
		self.animation_frame = 0
		self.xflip = False
		self.yflip = False
		self.rotate_angle = 0

	def render(self, display, scroll=[0,0]):display.blit(self.image, (self.rect.x-scroll[0], self.rect.y-scroll[1]))

	def check_collidelist(self, rects):
		collisions = []
		for rect in rects:
			if self.rect.colliderect(rect):collisions.append(rect)
		return collisions

	def move(self, movement, rects, only_xmovement=False, only_ymovement=False):
		if isinstance(rects, pygame.Rect):rects = [rects]
		collision_types = {'top':False,'bottom':False,'right':False,'left':False}
		self.rect.x += movement[0]
		hit_list = self.check_collidelist(rects)
		for tile in hit_list:
			if movement[0] > 0:
				if not only_ymovement:self.rect.right = tile.left
				collision_types['right'] = True
			elif movement[0] < 0:
				if not only_ymovement:self.rect.left = tile.right
				collision_types['left'] = True
		self.rect.y += movement[1]
		hit_list = self.check_collidelist(rects)
		for tile in hit_list:
			if movement[1] > 0:
				if not only_xmovement:self.rect.bottom = tile.top
				collision_types['bottom'] = True
			elif movement[1] < 0:
				if not only_xmovement:self.rect.top = tile.bottom
				collision_types['top'] = True
		return collision_types

	def get_frame_durations(self):
		frame_durations = {}
		with open("D:\\Programming\\Python\\Flappy_Bird\\data\\frame_durations.txt") as f:
			data_str = f.read().split('\n')
			for i in range(len(data_str)):
				data_str[i] = data_str[i].split(':')
				data_str[i][1] = data_str[i][1].split(',')
				for j in range(len(data_str[i][1])):data_str[i][1][j] = int(data_str[i][1][j])
			for i in data_str:frame_durations[i[0]] = i[1]
		return frame_durations

	def load_animations(self, name, colorkey=-1 ,extention=".png"):
		frame_duration = self.get_frame_durations()[name]
		frame_data = []
		name = name.split('\\')
		name = f"{name[0]}\\{name[1]}\\{name[1]}"
		for i in range(len(frame_duration)):
			frame_id = f"{name}_{i}"
			frame_loc = f"D:\\Programming\\Python\\Flappy_Bird\\data\\animations\\{frame_id}{extention}"
			frame_img = pygame.image.load(frame_loc).convert()
			frame_img.set_colorkey(colorkey)
			self.animation_frames[frame_id] = frame_img.copy()
			for j in range(frame_duration[i]):frame_data.append(frame_id)
		return frame_data

	def load_all_animations(self, **kwargs):
		for i in kwargs:
			if isinstance(kwargs[i], str):self.animation_database[i] = self.load_animations(kwargs[i])
			else:self.animation_database[i] = self.load_animations(kwargs[i][0], colorkey=kwargs[i][1])
		
	def change_animation_action(self, new_action=None, xflip=None, yflip=None, rotate_angle=None):
		if new_action != None and self.animation_action != new_action:
			self.animation_action = new_action
			self.animation_frame = -1
		if xflip != None:self.xflip = xflip
		if yflip != None:self.yflip = yflip
		if rotate_angle != None: self.rotate_angle = rotate_angle

	def animate(self, display, scroll=[0,0]):
		self.animation_frame = (self.animation_frame + 1) % len(self.animation_database[self.animation_action])
		image = self.animation_frames[self.animation_database[self.animation_action][self.animation_frame]]
		display.blit(pygame.transform.rotate(pygame.transform.flip(image, self.xflip, self.yflip), self.rotate_angle), (self.rect[0]-scroll[0], self.rect[1]-scroll[1]))