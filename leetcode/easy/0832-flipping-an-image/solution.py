class Solution(object):
    def flipAndInvertImage(self, image):
        n = len(image)
        for i in range(n):
            image[i].reverse()
            for j in range(n):
                image[i][j] = 1 - image[i][j]
        return image