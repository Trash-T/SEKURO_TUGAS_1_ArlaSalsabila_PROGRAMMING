#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, String
import tkinter as tk
from threading import Thread
import math

class SumpitNode(Node):
    def __init__(self, root):
        super().__init__("sumpit_node")
        self.root = root
        self.root.geometry("500x500")
        self.root.title("Sumpit Otomatis")

        self.publish_jarak = self.create_publisher(Int32, "sensor", 10)

        # -- TKINTER --
        self.canvas = tk.Canvas(root, width=500, height=500, bg="white")
        self.canvas.pack()

        self.center_x = 250
        self.sensor_y = 100

        # Gambar Sensor
        self.canvas.create_rectangle(self.center_x - 20, self.sensor_y - 10, self.center_x + 20, self.sensor_y + 10, fill="#871111", outline="black")
        # Gambar LED
        self.led = self.canvas.create_oval(self.center_x - 10, 50, self.center_x + 10, 70, fill="gray")

        # Config sumpit
        # Pivot sumpit
        self.sumpit_topx_kiri = self.center_x - 15
        self.sumpit_topy_kiri = self.sensor_y
        self.sumpit_topx_kanan = self.center_x + 15
        self.sumpit_topy_kanan = self.sensor_y

        self.panjang_sumpit = 220
        self.warna_sumpit = "#552F13"
        
        self.sumpit_kiri = self.canvas.create_line(0, 0, 0, 0, width=10, fill=self.warna_sumpit, capstyle=tk.ROUND)
        self.sumpit_kanan = self.canvas.create_line(0, 0, 0, 0, width=10, fill=self.warna_sumpit, capstyle=tk.ROUND)
        
        # Benda (kursor)
        self.benda = self.canvas.create_oval(0, 0, 0, 0, fill="orange", outline="black")

        # Posisi awal sumpit
        self.gambar_sumpit(sudutDerajat=35)

        self.canvas.bind("<Motion>", self.mouse_move_callback)

        self.create_subscription(String, "command_sumpit", self.update_status, 10)
        self.get_logger().info("Sumpit Node sudah jalan.")

    def gambar_sumpit(self, sudutDerajat):
        radian_kiri = math.radians(180 + sudutDerajat) 
        radian_kanan = math.radians(180 - sudutDerajat) 

        sumpit_endx_kiri = self.sumpit_topx_kiri + (self.panjang_sumpit * math.sin(radian_kiri))
        sumpit_endy_kiri = self.sumpit_topy_kiri - (self.panjang_sumpit * math.cos(radian_kiri))

        sumpit_endx_kanan = self.sumpit_topx_kanan + (self.panjang_sumpit * math.sin(radian_kanan))
        sumpit_endy_kanan = self.sumpit_topy_kanan - (self.panjang_sumpit * math.cos(radian_kanan))

        self.canvas.coords(self.sumpit_kiri, self.sumpit_topx_kiri, self.sumpit_topy_kiri, sumpit_endx_kiri, sumpit_endy_kiri)
        self.canvas.coords(self.sumpit_kanan, self.sumpit_topx_kanan, self.sumpit_topy_kanan, sumpit_endx_kanan, sumpit_endy_kanan)
        
    def mouse_move_callback(self, event):
        radius_benda = 10
        self.canvas.coords(self.benda, event.x - radius_benda, event.y - radius_benda, event.x + radius_benda, event.y + radius_benda)

        jarak_y = event.y - self.sensor_y
        jarak_x = abs(event.x - self.center_x)

        # Logika area sensor
        is_inside_radarSensor = False
        if jarak_y > 0:
            radian_sudut_benda = math.atan2(jarak_x, jarak_y)
            if radian_sudut_benda <= math.radians(35):
                is_inside_radarSensor = True
        
        if is_inside_radarSensor:
            jarak = int(jarak_y / 15)
        else:
            jarak = 999

        msg = Int32()
        msg.data = jarak
        self.publish_jarak.publish(msg)

    def update_status(self, msg):
        if msg.data == "JEPIT":
            self.gambar_sumpit(sudutDerajat=0)
            self.canvas.itemconfig(self.led, fill="green")
        else:
            self.gambar_sumpit(sudutDerajat=35)
            self.canvas.itemconfig(self.led, fill="gray")

def main():
    rclpy.init()
    root = tk.Tk()
    node = SumpitNode(root)
    thread = Thread(target=rclpy.spin, args=(node, ), daemon=True)
    thread.start()
    root.mainloop()
    rclpy.shutdown()

if __name__ == "__main__":
    main()