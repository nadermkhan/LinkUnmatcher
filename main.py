import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
import os
from threading import Thread
import time
import ctypes
import sys

# Enable DPI awareness on Windows
if sys.platform == 'win32':
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except:
            pass

class LinkedInURLMatcher:
    def __init__(self, root):
        self.root = root
        self.root.title("LinkedIn URL Matcher - Professional Tool")
        
        # Get screen dimensions for responsive design
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        
        # Calculate window size (80% of screen)
        window_width = int(screen_width * 0.7)
        window_height = int(screen_height * 0.75)
        
        # Center the window
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.root.minsize(900, 650)
        
        # Variables
        self.primary_file = tk.StringVar()
        self.secondary_file = tk.StringVar()
        self.output_file = tk.StringVar()
        
        # Configure style with larger fonts
        self.setup_styles()
        
        # Colors
        self.bg_color = "#f8f9fa"
        self.primary_color = "#0077b5"
        self.success_color = "#28a745"
        self.danger_color = "#dc3545"
        self.text_color = "#2c3e50"
        self.secondary_text = "#6c757d"
        
        self.root.configure(bg=self.bg_color)
        
        # Create Canvas and Scrollbar
        self.create_scrollable_frame()
        
        # Create main container with padding (now inside scrollable frame)
        main_container = tk.Frame(self.scrollable_frame, bg=self.bg_color)
        main_container.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Header Section
        self.create_header(main_container)
        
        # File Selection Section
        self.create_file_section(main_container)
        
        # Progress Section
        self.create_progress_section(main_container)
        
        # Statistics Section
        self.create_stats_section(main_container)
        
        # Button Section
        self.create_button_section(main_container)
        
        # Update scroll region after all widgets are created
        self.root.after(100, self.update_scroll_region)
    
    def create_scrollable_frame(self):
        """Create a scrollable frame for the entire application"""
        # Create main container frame
        container = tk.Frame(self.root, bg=self.bg_color)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Create canvas
        self.canvas = tk.Canvas(container, bg=self.bg_color, highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Create scrollbar
        scrollbar = ttk.Scrollbar(container, orient=tk.VERTICAL, command=self.canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Configure canvas
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create frame inside canvas
        self.scrollable_frame = tk.Frame(self.canvas, bg=self.bg_color)
        self.canvas_frame = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        
        # Bind events for scrolling
        self.scrollable_frame.bind("<Configure>", self.on_frame_configure)
        self.canvas.bind("<Configure>", self.on_canvas_configure)
        
        # Bind mouse wheel for scrolling
        self.bind_mousewheel()

    def on_frame_configure(self, event=None):
        """Update scroll region when frame size changes"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def on_canvas_configure(self, event):
        """Update the canvas window width when canvas size changes"""
        canvas_width = event.width
        self.canvas.itemconfig(self.canvas_frame, width=canvas_width)

    def update_scroll_region(self):
        """Update the scroll region after all widgets are loaded"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def bind_mousewheel(self):
        """Bind mouse wheel events for scrolling"""
        # Windows and MacOS
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
        # Linux
        self.canvas.bind_all("<Button-4>", self.on_mousewheel)
        self.canvas.bind_all("<Button-5>", self.on_mousewheel)

    def on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        # Check if content is scrollable
        if self.canvas.winfo_height() < self.scrollable_frame.winfo_reqheight():
            # Windows
            if event.delta:
                self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            # Linux
            else:
                if event.num == 4:
                    self.canvas.yview_scroll(-1, "units")
                elif event.num == 5:
                    self.canvas.yview_scroll(1, "units")

    def unbind_mousewheel(self):
        """Unbind mouse wheel events (useful when destroying the window)"""
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")
        
    def setup_styles(self):
        """Configure ttk styles with larger fonts"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure Progressbar
        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor='#e9ecef',
            background='#0077b5',
            darkcolor='#0077b5',
            lightcolor='#0077b5',
            bordercolor='#dee2e6',
            borderwidth=1
        )
        
        # Configure Scrollbar for better appearance
        style.configure(
            "Vertical.TScrollbar",
            gripcount=0,
            background="#0077b5",
            darkcolor="#005a87",
            lightcolor="#0077b5",
            troughcolor="#e9ecef",
            bordercolor="#dee2e6",
            arrowcolor="white",
            borderwidth=1,
            arrowsize=15
        )
        
        style.map("Vertical.TScrollbar",
            background=[('active', '#005a87'), ('pressed', '#003d5c')]
        )
        
    def create_header(self, parent):
        """Create header section with title and description"""
        header_frame = tk.Frame(parent, bg=self.bg_color)
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Main Title
        title_label = tk.Label(
            header_frame,
            text="🔗 LinkedIn URL Matcher Tool",
            font=("Segoe UI", 28, "bold"),
            bg=self.bg_color,
            fg=self.primary_color
        )
        title_label.pack()
        
        # Subtitle
        subtitle_label = tk.Label(
            header_frame,
            text="Fast & Efficient CSV LinkedIn URL Comparison",
            font=("Segoe UI", 14),
            bg=self.bg_color,
            fg=self.secondary_text
        )
        subtitle_label.pack(pady=(5, 0))
        
        # Separator
        separator = ttk.Separator(header_frame, orient='horizontal')
        separator.pack(fill=tk.X, pady=(20, 0))
        
        # Description
        desc_frame = tk.Frame(header_frame, bg="#e8f4f8", relief=tk.FLAT, bd=1)
        desc_frame.pack(fill=tk.X, pady=(20, 0))
        
        desc_label = tk.Label(
            desc_frame,
            text="📌 This tool compares 'linkedin_url' column from Primary CSV with 'Person Linkedin Url' column from Secondary CSV\nand exports all unmatched URLs to a new file.",
            font=("Segoe UI", 12),
            bg="#e8f4f8",
            fg=self.text_color,
            justify=tk.LEFT,
            pady=15,
            padx=20
        )
        desc_label.pack()
        
    def create_file_section(self, parent):
        """Create file selection section"""
        file_container = tk.Frame(parent, bg=self.bg_color)
        file_container.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Primary CSV Section
        self.create_file_input(
            file_container,
            "📁 Primary CSV File",
            "Select the primary CSV file with 'linkedin_url' column",
            self.primary_file,
            self.select_primary_file,
            0
        )
        
        # Secondary CSV Section
        self.create_file_input(
            file_container,
            "📁 Secondary CSV File",
            "Select the secondary CSV file with 'Person Linkedin Url' column",
            self.secondary_file,
            self.select_secondary_file,
            1
        )
        
        # Output File Section
        self.create_file_input(
            file_container,
            "💾 Output File Location",
            "Choose where to save the unmatched URLs",
            self.output_file,
            self.select_output_file,
            2
        )
        
    def create_file_input(self, parent, title, description, text_var, command, row):
        """Create individual file input section"""
        frame = tk.Frame(parent, bg=self.bg_color)
        frame.pack(fill=tk.X, pady=(0, 20))
        
        # Title and description
        header_frame = tk.Frame(frame, bg=self.bg_color)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            header_frame,
            text=title,
            font=("Segoe UI Semibold", 14),
            bg=self.bg_color,
            fg=self.text_color
        )
        title_label.pack(anchor='w')
        
        desc_label = tk.Label(
            header_frame,
            text=description,
            font=("Segoe UI", 11),
            bg=self.bg_color,
            fg=self.secondary_text
        )
        desc_label.pack(anchor='w', pady=(2, 5))
        
        # Input frame
        input_frame = tk.Frame(frame, bg=self.bg_color)
        input_frame.pack(fill=tk.X)
        
        # Entry field
        entry = tk.Entry(
            input_frame,
            textvariable=text_var,
            font=("Segoe UI", 12),
            relief=tk.SOLID,
            bd=2,
            bg="white",
            fg=self.text_color
        )
        entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8)
        
        # Browse button
        browse_btn = tk.Button(
            input_frame,
            text="Browse",
            command=command,
            font=("Segoe UI Semibold", 12),
            bg=self.primary_color,
            fg="white",
            padx=25,
            pady=8,
            cursor="hand2",
            relief=tk.FLAT,
            bd=0
        )
        browse_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # Hover effect
        browse_btn.bind("<Enter>", lambda e: browse_btn.config(bg="#005a87"))
        browse_btn.bind("<Leave>", lambda e: browse_btn.config(bg=self.primary_color))
        
    def create_progress_section(self, parent):
        """Create progress section"""
        self.progress_frame = tk.Frame(parent, bg=self.bg_color)
        self.progress_frame.pack(fill=tk.X, pady=(20, 10))
        
        self.progress_label = tk.Label(
            self.progress_frame,
            text="",
            font=("Segoe UI Semibold", 13),
            bg=self.bg_color,
            fg=self.text_color
        )
        self.progress_label.pack()
        
        self.progress_bar = ttk.Progressbar(
            self.progress_frame,
            length=600,
            mode='indeterminate',
            style="Custom.Horizontal.TProgressbar"
        )
        
    def create_stats_section(self, parent):
        """Create statistics section"""
        self.stats_frame = tk.Frame(parent, bg=self.bg_color)
        self.stats_frame.pack(fill=tk.X, pady=(10, 20))
        
        # Stats container with border
        self.stats_container = tk.Frame(
            self.stats_frame,
            bg="white",
            relief=tk.SOLID,
            bd=1
        )
        
        self.stats_label = tk.Label(
            self.stats_container,
            text="",
            font=("Segoe UI", 12),
            bg="white",
            fg=self.text_color,
            justify=tk.LEFT,
            padx=20,
            pady=15
        )
        self.stats_label.pack()
        
    def create_button_section(self, parent):
        """Create button section"""
        button_frame = tk.Frame(parent, bg=self.bg_color)
        button_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(20, 0))
        
        # Center buttons container
        button_container = tk.Frame(button_frame, bg=self.bg_color)
        button_container.pack()
        
        # Process Button
        self.process_btn = tk.Button(
            button_container,
            text="🚀 Process Files",
            command=self.process_files_threaded,
            font=("Segoe UI Semibold", 14),
            bg=self.success_color,
            fg="white",
            padx=40,
            pady=15,
            cursor="hand2",
            relief=tk.FLAT,
            bd=0
        )
        self.process_btn.pack(side=tk.LEFT, padx=10)
        
        # Clear Button
        self.clear_btn = tk.Button(
            button_container,
            text="🔄 Clear All",
            command=self.clear_all,
            font=("Segoe UI Semibold", 14),
            bg=self.danger_color,
            fg="white",
            padx=30,
            pady=15,
            cursor="hand2",
            relief=tk.FLAT,
            bd=0
        )
        self.clear_btn.pack(side=tk.LEFT, padx=10)
        
        # Exit Button
        exit_btn = tk.Button(
            button_container,
            text="❌ Exit",
            command=self.root.quit,
            font=("Segoe UI Semibold", 14),
            bg=self.secondary_text,
            fg="white",
            padx=30,
            pady=15,
            cursor="hand2",
            relief=tk.FLAT,
            bd=0
        )
        exit_btn.pack(side=tk.LEFT, padx=10)
        
        # Hover effects
        self.process_btn.bind("<Enter>", lambda e: self.process_btn.config(bg="#218838"))
        self.process_btn.bind("<Leave>", lambda e: self.process_btn.config(bg=self.success_color))
        
        self.clear_btn.bind("<Enter>", lambda e: self.clear_btn.config(bg="#c82333"))
        self.clear_btn.bind("<Leave>", lambda e: self.clear_btn.config(bg=self.danger_color))
        
        exit_btn.bind("<Enter>", lambda e: exit_btn.config(bg="#5a6268"))
        exit_btn.bind("<Leave>", lambda e: exit_btn.config(bg=self.secondary_text))
        
    def select_primary_file(self):
        """Select primary CSV file"""
        filename = filedialog.askopenfilename(
            title="Select Primary CSV File",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.primary_file.set(filename)
            
    def select_secondary_file(self):
        """Select secondary CSV file"""
        filename = filedialog.askopenfilename(
            title="Select Secondary CSV File",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.secondary_file.set(filename)
            
    def select_output_file(self):
        """Select output CSV file location"""
        filename = filedialog.asksaveasfilename(
            title="Save Output CSV As",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.output_file.set(filename)
            
    def clear_all(self):
        """Clear all selections"""
        self.primary_file.set("")
        self.secondary_file.set("")
        self.output_file.set("")
        self.progress_label.config(text="")
        self.stats_label.config(text="")
        self.stats_container.pack_forget()
        # Scroll to top after clearing
        self.canvas.yview_moveto(0)
        
    def process_files_threaded(self):
        """Process files in a separate thread"""
        thread = Thread(target=self.process_files)
        thread.daemon = True
        thread.start()
        
    def process_files(self):
        """Process the CSV files and find unmatched URLs"""
        try:
            # Validate inputs
            if not self.primary_file.get():
                messagebox.showerror("Error", "Please select a primary CSV file")
                return
                
            if not self.secondary_file.get():
                messagebox.showerror("Error", "Please select a secondary CSV file")
                return
                
            if not self.output_file.get():
                messagebox.showerror("Error", "Please select an output file location")
                return
            
            # Disable buttons and show progress
            self.process_btn.config(state=tk.DISABLED)
            self.clear_btn.config(state=tk.DISABLED)
            self.progress_bar.pack(pady=10)
            self.progress_bar.start(10)
            self.progress_label.config(text="⏳ Processing files...", fg=self.primary_color)
            
            start_time = time.time()
            
            # Read CSV files with optimization
            self.progress_label.config(text="📖 Reading primary CSV file...")
            primary_df = pd.read_csv(
                self.primary_file.get(),
                usecols=['linkedin_url'],
                dtype={'linkedin_url': str},
                na_filter=False,
                low_memory=False
            )
            
            self.progress_label.config(text="📖 Reading secondary CSV file...")
            secondary_df = pd.read_csv(
                self.secondary_file.get(),
                usecols=['Person Linkedin Url'],
                dtype={'Person Linkedin Url': str},
                na_filter=False,
                low_memory=False
            )
            
            # Clean and normalize URLs for better matching
            self.progress_label.config(text="🔍 Analyzing LinkedIn URLs...")
            
            # Remove empty strings and convert to lowercase for comparison
            primary_urls = set(primary_df['linkedin_url'].str.strip().str.lower())
            primary_urls.discard('')  # Remove empty string if present
            
            secondary_urls = set(secondary_df['Person Linkedin Url'].str.strip().str.lower())
            secondary_urls.discard('')  # Remove empty string if present
            
            # Find unmatched URLs (using set difference for speed)
            unmatched_urls = primary_urls - secondary_urls
            
            # Create DataFrame with original case URLs
            self.progress_label.config(text="💾 Creating output file...")
            primary_df_original = pd.read_csv(
                self.primary_file.get(),
                usecols=['linkedin_url'],
                dtype={'linkedin_url': str},
                na_filter=False
            )
            
            # Filter to get unmatched URLs with original case
            unmatched_df = primary_df_original[
                primary_df_original['linkedin_url'].str.strip().str.lower().isin(unmatched_urls)
            ]
            
            # Remove duplicates
            unmatched_df = unmatched_df.drop_duplicates(subset=['linkedin_url'])
            
            # Save to output file
            unmatched_df.to_csv(self.output_file.get(), index=False)
            
            # Calculate statistics
            end_time = time.time()
            processing_time = end_time - start_time
            
            total_primary = len(primary_urls)
            total_secondary = len(secondary_urls)
            total_unmatched = len(unmatched_urls)
            match_rate = ((total_primary - total_unmatched) / total_primary * 100) if total_primary > 0 else 0
            
            # Update UI
            self.progress_bar.stop()
            self.progress_bar.pack_forget()
            self.progress_label.config(
                text=f"✅ Processing completed successfully in {processing_time:.2f} seconds",
                fg=self.success_color
            )
            
            # Show statistics
            self.stats_container.pack(fill=tk.X, pady=(10, 0))
            stats_text = f"""📊 Processing Statistics:

    ▪ Primary CSV URLs: {total_primary:,}
    ▪ Secondary CSV URLs: {total_secondary:,}
    ▪ Matched URLs: {total_primary - total_unmatched:,}
    ▪ Unmatched URLs: {total_unmatched:,}
    ▪ Match Rate: {match_rate:.1f}%
    ▪ Processing Time: {processing_time:.2f} seconds
    
    📁 Output saved to: {os.path.basename(self.output_file.get())}"""
            
            self.stats_label.config(text=stats_text)
            
            # Update scroll region to include new content
            self.root.after(100, self.update_scroll_region)
            
            # Success message
            result = messagebox.askyesno(
                "Success",
                f"✅ Processing completed successfully!\n\n"
                f"Found {total_unmatched:,} unmatched URLs\n"
                f"Match Rate: {match_rate:.1f}%\n"
                f"Processing Time: {processing_time:.2f} seconds\n\n"
                f"Results saved to:\n{self.output_file.get()}\n\n"
                f"Would you like to open the output file location?"
            )
            
            if result and sys.platform == 'win32':
                os.startfile(os.path.dirname(self.output_file.get()))
            
        except KeyError as e:
            self.progress_bar.stop()
            self.progress_bar.pack_forget()
            messagebox.showerror(
                "Column Error",
                f"❌ Required column not found: {str(e)}\n\n"
                f"Please ensure:\n"
                f"• Primary CSV has 'linkedin_url' column\n"
                f"• Secondary CSV has 'Person Linkedin Url' column"
            )
            self.progress_label.config(
                text="❌ Processing failed - Column not found",
                fg=self.danger_color
            )
            
        except Exception as e:
            self.progress_bar.stop()
            self.progress_bar.pack_forget()
            messagebox.showerror("Error", f"❌ An error occurred:\n{str(e)}")
            self.progress_label.config(
                text="❌ Processing failed",
                fg=self.danger_color
            )
            
        finally:
            self.process_btn.config(state=tk.NORMAL)
            self.clear_btn.config(state=tk.NORMAL)

def main():
    root = tk.Tk()
    
    # Set application icon (optional)
    try:
        root.iconbitmap(default='icon.ico')
    except:
        pass
    
    app = LinkedInURLMatcher(root)
    
    # Clean up mouse wheel bindings on close
    def on_closing():
        app.unbind_mousewheel()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()