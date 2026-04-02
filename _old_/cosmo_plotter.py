import matplotlib.pyplot as plt


photon_size = 8
gal_size = 100
line_size = 1

hubble_radius = [0, 0, 0, 0, 0, 0, 0]

gal_range = [-3, -2, -1, 0, 1, 2, 3]
gal_range_expansion_stops = [-3, -2, -1, 0, 0, 0, 0]

time_7 = [0, 1, 2, 3, 4, 5, 6]

photon_4 = [0, 0, 0, 0]
time_photon_4 = [3, 4, 5, 6]

photon_1 = [-2, -2.1, -2.2, -2.3, -2.4, -2.5]
time_photon_1 = [1, 2, 3, 4, 5, 6]

photon_5 = [1, 1.1, 1.2]
time_photon_5 = [4, 5, 6]

hubble_radius_stops_t3 = [0, 0, 0, 0, 1000, 1000, 1000]
hubble_radius_expansion_slows = [-10, -8, -6, -4, -2, 0, 0]

photon_3_break = [-1, -1, -1, -1, -1.33, -1.67, -2, -2.33, -2.67, -3]
time_photon_3 = [2, 2.33, 2.67, 3, 3.33, 3.67, 4, 4.33, 4.67, 5]



# photon_0 = [-.9, -1, -1.1, -1.2, -1.3]
# photon_2 = [1.1, 1.2, 1.3]
# time_5 = [0, 1, 2, 3, 4]
# time_4 = [1, 2, 3, 4]
# time_3 = [2, 3, 4]


plt.figure(figsize = (8,8))

plt.plot(hubble_radius_expansion_slows, time_7, linestyle = '-.', color = "k", linewidth=line_size, label = "surface of the Hubble Sphere")
plt.scatter(gal_range, time_7, marker = "x", color = "k", s=gal_size, label = "galaxy")
# plt.scatter(photon_3_break, time_photon_3, marker = "8", color = "k", s=photon_size, label = "photon")


#plt.scatter(photon_2, time_3, marker = "o", color = "k", s=photon_size)
#plt.scatter(photon_0, time_5, marker = "*", color = "k", s=photon_size)

plt.ylabel("time (seconds)", fontsize = 15)
plt.xlabel("proper distance (light-seconds)", fontsize = 15)
plt.legend(loc = "upper left")
plt.xticks(rotation = 45, ticks = gal_range, labels = ["$D_H-3$", "$D_H-2$", "$D_H-1$", "$D_H$", "$D_H+1$", "$D_H+2$", "$D_H+3$"])
# plt.xticks(ticks = gal_range, labels = ["$-3$", "$-2$", "$-1$", "$0$", "$1$", "$2$", "$3$"])

# plt.xlim([-3, 3])

manager = plt.get_current_fig_manager()
manager.window.wm_geometry("+625+25")

plt.show(block = False)