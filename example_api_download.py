import json, requests

def download_file(endpoint, token):
  url = "https://gpro.net/gb/backend/api/v2/" + endpoint
  filename = "data/" + endpoint + ".json"
  """
  Downloads a file from the given URL and saves it to the specified filename.

  Args:
    endpoint: The API endpoint to download.
    token: The user token for authentication
  """
  try:
    header = {'Authorization': 'Bearer '+token}
    response = requests.get(url, headers = header)
    response.raise_for_status()  # Raise an exception for bad status codes

    with open(filename,"w") as file:
      json.dump(response.json(), file, indent=2,
                ensure_ascii=False, sort_keys=False)

    print(f"File downloaded successfully to '{filename}'")

  except requests.exceptions.RequestException as e:
    print(f"An error occurred during downloading: {e}")
