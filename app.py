def do_GET(self):
    parsed_url = urlparse(self.path)

    if parsed_url.path == '/api/recommend':
        query_params = parse_qs(parsed_url.query)
        crop = query_params.get('crop', [''])[0].lower()
        region = query_params.get('region', [''])[0].lower()

        crop_data = DATABASE.get(crop, {})
        response_data = crop_data.get(region, DEFAULT_RESPONSE)

        response_json = json.dumps(response_data)

        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Content-Length', str(len(response_json)))
        self.end_headers()
        self.wfile.write(response_json.encode('utf-8'))

    elif parsed_url.path == '/':
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b"Kisan API is running 🚀")

    else:
        self.send_response(404)
        self.end_headers()