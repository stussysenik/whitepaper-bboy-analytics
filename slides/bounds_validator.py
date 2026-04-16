import tkinter as tk
import random

class BoundsValidator:
    def __init__(self, width=1920, height=1080, scale=0.5):
        self.root = tk.Tk()
        self.root.title("MTS Framework — Bounds & Pixel Validator")
        
        # Scale for display but compute in raw pixels
        self.raw_w = width
        self.raw_h = height
        self.scale = scale
        self.display_w = int(width * scale)
        self.display_h = int(height * scale)
        
        self.canvas = tk.Canvas(self.root, width=self.display_w, height=self.display_h, bg='white')
        self.canvas.pack(padx=20, pady=20)
        
        self.status_label = tk.Label(self.root, text="Status: WITHIN BOUNDS", font=("Arial", 14), fg="green")
        self.status_label.pack()
        
        self.pixel_label = tk.Label(self.root, text="Pixels: (0, 0)", font=("Courier", 12))
        self.pixel_label.pack()

        # Simulated joint (x, y)
        self.joint_x = width // 2
        self.joint_y = height // 2
        self.vel_x = random.randint(-20, 20)
        self.vel_y = random.randint(-20, 20)
        
        self.marker = self.canvas.create_oval(0, 0, 10, 10, fill="blue")
        
        self.update()
        self.root.mainloop()

    def update(self):
        # Update physics
        self.joint_x += self.vel_x
        self.joint_y += self.vel_y
        
        # Check bounds (The "Compute your pixels" part)
        is_oob = False
        oob_reasons = []
        
        if self.joint_x < 0:
            is_oob = True
            oob_reasons.append(f"X < 0 ({self.joint_x})")
        elif self.joint_x > self.raw_w:
            is_oob = True
            oob_reasons.append(f"X > {self.raw_w} ({self.joint_x})")
            
        if self.joint_y < 0:
            is_oob = True
            oob_reasons.append(f"Y < 0 ({self.joint_y})")
        elif self.joint_y > self.raw_h:
            is_oob = True
            oob_reasons.append(f"Y > {self.raw_h} ({self.joint_y})")

        # Update UI
        disp_x = self.joint_x * self.scale
        disp_y = self.joint_y * self.scale
        self.canvas.coords(self.marker, disp_x-5, disp_y-5, disp_x+5, disp_y+5)
        
        self.pixel_label.config(text=f"Raw Pixels: ({int(self.joint_x)}, {int(self.joint_y)})")
        
        if is_oob:
            self.status_label.config(text=f"OUT OF BOUNDS: {', '.join(oob_reasons)}", fg="red")
            self.canvas.itemconfig(self.marker, fill="red")
            # Simple bounce for simulation
            if self.joint_x < -100 or self.joint_x > self.raw_w + 100: self.vel_x *= -1
            if self.joint_y < -100 or self.joint_y > self.raw_h + 100: self.vel_y *= -1
        else:
            self.status_label.config(text="Status: WITHIN BOUNDS", fg="green")
            self.canvas.itemconfig(self.marker, fill="blue")

        # Add some random "jitter" to simulate move energy
        self.vel_x += random.uniform(-2, 2)
        self.vel_y += random.uniform(-2, 2)
        
        self.root.after(30, self.update)

if __name__ == "__main__":
    BoundsValidator()
