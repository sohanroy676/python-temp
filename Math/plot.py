import matplotlib.pyplot as plt
import numpy as np
import matplotlib.scale as mscale
from matplotlib.ticker import FixedLocator, NullFormatter

# fig, axs = plt.subplot_mosaic('linear', layout='constrained')
xpoints = np.array([0, 230, 460, 680, 890, 1080, 1260, 1430])
ypoints = np.array([0, 95.83, 97.45, 100, 98.88, 98.18, 95.45, 94.0])
# ax = axs['linear']
# axs.set_xscale('linear')
# axs.set_yscale('linear')
plt.plot(xpoints, ypoints, 'o')
plt.show()