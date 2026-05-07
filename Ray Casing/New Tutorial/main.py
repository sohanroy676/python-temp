from classes import *

def main(fn):
	WIDTH = 320
	HEIGHT = 200
	camera = Vector3(0, 0, -1)
	objects = [Sphere(Point(0,0,0), 0.05, Color.fromHex("FF0000"))]
	scene = Scene(camera, objects, WIDTH, HEIGHT)
	engine = RenderEngine()
	img = engine.render(scene)

	with open(fn+".ppm", 'w') as name:
		img.writePPM(name)

if __name__ == "__main__":
	main("Test")