import cv2

folder = "../datasets/hand-keypoints"
name = "IMG_00000001"

picture = cv2.imread(f"{folder}/images/train/{name}.jpg")
height, width, channels = picture.shape

text = open(f"{folder}/labels/train/{name}.txt").read()
numbers = text.split()

center_x = float(numbers[1]) * width
center_y = float(numbers[2]) * height
box_width = float(numbers[3]) * width
box_height = float(numbers[4]) * height

left = int(center_x - box_width/2)
right = int(center_x + box_width/2)
top = int(center_y - box_height/2)
bottom = int(center_y + box_height/2)

cv2.rectangle(picture, (left, top), (right, bottom), (0, 255, 0), 2)
cv2.imshow("Label", picture)
cv2.waitKey(0)
cv2.destroyAllWindows()
