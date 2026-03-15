import requests

def get_zipcode_from_address(address: str, api_key: str) -> str:
    """
    Takes an address and returns the zip code of that address using ArcGIS API.
    """
    # ArcGIS API endpoint
    url = "https://geocode-api.arcgis.com/arcgis/rest/services/World/GeocodeServer/findAddressCandidates"
    
    # Parameters to send to API
    params = {
        "singleLine": address,      
        "f": "json",                
        "outFields": "Postal",      
        "maxLocations": 1,          
        "token": api_key            
    }
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        # check if we found  zip code or not
        if "candidates" in data and len(data["candidates"]) > 0:
            zipcode = data["candidates"][0]["attributes"].get("Postal")
            return zipcode
        else:
            return "Address not found."
            
    except Exception as e:
        return f"Error : {e}"


if __name__ == "__main__":
    
    ARCGIS_API_KEY = "AAPTaN9v0UB-SNh9G90vlxID-kg..YApbCzW4KqhjKoBwg7xleAQuoUa_oKY0UoMs4_wOE1qfI5xVJZsjLjk-F4Rdxtr2hqy2bwRJcZ0XlglHs1bvb7y9jHC6xJ6qhzu8ijiVRMEtqMIxf9Ddao-MOUOHs-b_kRAlapbnDUk4X1kwNy7fsaXFKuEpV0jdl4vDci-LDQ0Th_aYArfhclBYKZDeqW6bp3HKpvhWetatEZvbACc_Ap4p_gFchTS74c2niKU9DgnPYhOh2hdJ1p38xrI.AT1_9nCnIRbM"
    
    test_addresses = [
        "Disneyland Park, Anaheim, CA"
    ]
    
    for addr in test_addresses:
        print(f"\Zip code of: {addr}")
        zip_result = get_zipcode_from_address(addr, ARCGIS_API_KEY)
        print(f"Zip Code: {zip_result}")
