
import cv2
import numpy as np
import random

# Read original image
image = cv2.imread("image.png", 0)

if image is None:
    print("Image not found!")
    exit()

# Add Gaussian noise
noise = np.random.normal(0, 25, image.shape)
noisy_image = np.clip(image + noise, 0, 255).astype(np.uint8)

# PSO parameters
num_particles = 5
iterations = 20
w = 0.5
c1 = 2
c2 = 2

# Each particle represents:
# [Gaussian sigma, kernel size]

particles = [
    [random.uniform(0.5, 5), random.uniform(3, 9)]
    for _ in range(num_particles)
]

velocities = [
    [random.uniform(-1, 1), random.uniform(-1, 1)]
    for _ in range(num_particles)
]

pbest = [p[:] for p in particles]
pbest_fitness = [float('inf')] * num_particles

gbest = None
gbest_fitness = float('inf')

# Fitness function
def fitness(position):
    sigma = max(0.5, position[0])
    ksize = max(3, min( nine := 9, int(round(position[1]))))

    if ksize % 2 == 0:
        ksize += 1 if ksize < 9 else -1

    denoised = cv2.GaussianBlur(
        noisy_image, (ksize, ksize), sigma
    )

    # Compare with original clean image
    mse = np.mean((image.astype(float) -
                   denoised.astype(float)) ** 2)

    return mse

# PSO algorithm
for iteration in range(iterations):

    for i in range(num_particles):

        current_fitness = fitness(particles[i])

        if current_fitness < pbest_fitness[i]:
            pbest_fitness[i] = current_fitness
            pbest[i] = particles[i][:]

        if current_fitness < gbest_fitness:
            gbest_fitness = current_fitness
            gbest = particles[i][:]

    # Update velocity and position
    for i in range(num_particles):

        for j in range(2):

            r1 = random.random()
            r2 = random.random()

            velocities[i][j] = (
                w * velocities[i][j]
                + c1 * r1 * (pbest[i][j] - particles[i][j])
                + c2 * r2 * (gbest[j] - particles[i][j])
            )

            particles[i][j] += velocities[i][j]

        # Restrict parameter values
        particles[i][0] = max(0.5, min(5, particles[i][0]))
        particles[i][1] = max(3, min(9, particles[i][1]))

    print("Iteration", iteration + 1,
          "Best MSE =", round(gbest_fitness, 2))

# Apply best Gaussian filter
best_sigma = gbest[0]
best_kernel = int(round(gbest[1]))

if best_kernel % 2 == 0:
    best_kernel += 1 if best_kernel < 9 else -1

result = cv2.GaussianBlur(
    noisy_image,
    (best_kernel, best_kernel),
    best_sigma
)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Noisy Image", noisy_image)
cv2.imshow("Denoised Image", result)

print("\nBest Sigma:", best_sigma)
print("Best Kernel Size:", best_kernel)
print("Minimum MSE:", gbest_fitness)

cv2.waitKey(0)
cv2.destroyAllWindows()
