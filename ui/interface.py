from customtkinter import*
import tkintermapview
from geopy.geocoders import Nominatim
import geocoder

class GeoLoc:
    def __init__(self,root):
        self.root = root
        self.root.title('GeoSpaceM')
        self.root.geometry("1100x700")
        self.root.configure(fg_color = '#030F0F')
        self.geolocator = Nominatim(
            user_agent="GeoSpaceM"
        )
        self.current_marker = None
        # responsive
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        # sidebar
        self.side_bar = CTkFrame(
            master=self.root,
            width=280,
            corner_radius=0, 
            fg_color="#03624c"                   
        )
        self.side_bar.grid(
            row = 0,
            column = 0,
            sticky = "nsew"
        )
        # logo
        self.logo_lbl = CTkLabel(
            master=self.side_bar,
            text='GeoSpaceM',
            text_color="#ffffff",
            font=CTkFont(
                "Poppins",
                50,
                "bold"
            )
        )
        self.logo_lbl.pack(
            padx=20,
            pady=(30,40)
        )
        # localisation info
    def localisation_info(self):
        
        self.local_info = CTkFrame(
            master=self.side_bar,
            fg_color='transparent'
        )
        self.local_info.pack(
            fill = 'x',
            padx = 20
        )
        self.lbl_status = CTkLabel(
            master=self.local_info,
            text="STATUT : connecté",
            text_color='#00DF82',
            font=CTkFont(
                "arial",
                18,
                "bold"   
            )
        )
        self.lbl_status.pack(anchor="w")

        self.city_lbl = CTkLabel(
            master=self.local_info,
            text="Ville : Daloa",
            font=CTkFont(
                "arial",
                18,
                "bold"   
            )
        )
        self.city_lbl.pack(
            anchor = "w",
            pady = (10, 0)
        )
        self.coord_lbl = CTkLabel(
            master=self.local_info,
            text=f"Lat: --\nLon: --",
            font=CTkFont(
                "arial",
                18,
                "bold"   
            )
        )
        self.coord_lbl.pack(anchor = "w")
    # button for initial position
    def position_button(self):
        self.btn_refresh = CTkButton(
            master=self.side_bar,
            text="Ma Position",
            fg_color="#00DF82",
            hover_color="#FE0C01",
            cursor ='hand2',
            corner_radius=20,
             font=CTkFont(
                "poppins",
                20,
                "bold"   
            ),
            
            command = self.get_current_location
            
        )
        self.btn_refresh.pack(
            padx=20,
            pady=40
        )
    # right content
    def right_content(self):
        self.right_frame = CTkFrame(
            master=self.root,
            corner_radius=20,
            fg_color="#03624c"
        )
        self.right_frame.grid(
            row = 0,
            column = 1,
            padx = 20,
            pady = 20,
            sticky = "nsew"
        )
        self.right_frame.grid_rowconfigure(1, weight=1)
        self.right_frame.grid_columnconfigure(0, weight=1)
    # search zone
    def search_content(self):
        self.search_entry = CTkEntry(
            master=self.right_frame,
            placeholder_text="Rechercher un endroit",
            placeholder_text_color="#867C7C",
            height=40,
            text_color='#000000',
            fg_color="#ffffff",
            bg_color="transparent",
            corner_radius=50,
            border_width=False,
            font=CTkFont(
                "poppins",
                18,
                "normal"
            )

        )
        self.search_entry.grid(
            row=0,
            column=0,
            padx=(20, 10),
            pady=20,
            sticky="ew"
        )
        self.search_btn = CTkButton(
            master=self.right_frame,
            text="Chercher",
            width=100,
            height=40,
            fg_color="#00DF82",
            hover_color="#FE0C01",
            cursor ='hand2',
            corner_radius=10,
             font=CTkFont(
                "poppins",
                20,
                "bold"   
            ),
            command=self.search_address
            
        )
        self.search_btn.grid(
            row = 0,
            column = 1,
            padx = (10, 20),
            pady = 20
        )

    # MAP
    def map_content(self):
        self.map_widget = tkintermapview.TkinterMapView(
            self.right_frame,
            corner_radius=10
        )
        
        self.map_widget.grid(
            row=1,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 20),
            sticky="nsew"
        )
        # Style Google Maps
        self.map_widget.set_tile_server(
            "https://mt0.google.com/vt/lyrs=m&hl=en&x={x}&y={y}&z={z}&s=Ga"
        )
    # default position
    def default_position(self):
        self.default_lat = 6.8774
        self.default_lon = -6.4502
        self.map_widget.set_position(
            self.default_lat,
            self.default_lon
        )
        self.map_widget.set_zoom(12)
        self.current_marker = self.map_widget.set_marker(
            self.default_lat,
            self.default_lon,
            text='Daloa'

        )
    def entry_touch(self):
        self.search_entry.bind(
            "<Return>",
            lambda envent: self.search_address()
        )
    # search address
    def search_address(self):
        address = self.search_entry.get().strip()
        if not address:
            return
        try:
            location  = self.geolocator.geocode(address)

            if location:
                latitude = location.latitude
                longitude = location.longitude
                self.map_widget.set_position(
                    latitude,
                    longitude
                )
                self.map_widget.set_zoom(14)
                if self.current_marker:
                    self.current_marker.delete()
                self.current_marker = self.map_widget.set_marker(
                    latitude,
                    longitude,
                    text=address
                )
                self.city_lbl.configure(
                    text = f"Ville : {address}"
                )
                self.coord_lbl.configure(
                    text =f"Lat: {latitude:.4f}\nLon: {longitude:.4f}"
                )
                print(f"""
Ville: {address},
Latitude : {latitude},
Longitude : {longitude}
""")
            else:
                print("Addresse introuvable")
        except Exception as e:
            print("Erreur:", e)
    def get_current_location(self):
        latitude = 6.8774
        longitude = -6.4502
        self.map_widget.set_position(
            latitude,
            longitude
        )

        self.map_widget.set_zoom(12)
        if self.current_marker:
            self.current_marker.delete()
        self.current_marker = self.map_widget.set_marker(
            latitude,
            longitude,
            text="Daloa"
        )
        self.city_lbl.configure(
            text= "Ville : Daloa"
        )
        self.coord_lbl.configure(
            text=f"Lat: {latitude}\nLon: {longitude}"
        )
        self.search_entry.delete(0, "end")

if __name__ =='__main__':
    root = CTk()
    object = GeoLoc(root)
    object.localisation_info()
    object.position_button()
    object.right_content()
    object.search_content()
    object.map_content()
    object.default_position()
    object.entry_touch()
    object.search_address()
    object.get_current_location
    root.mainloop()

        