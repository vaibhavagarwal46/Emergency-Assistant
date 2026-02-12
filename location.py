import geocoder
def get_location():
    g = geocoder.ip('me')
    if g.ok:
        return g.latlng
    return None
if __name__ == "__main__":
    loc = get_location()
    print("Your location is:", loc)
