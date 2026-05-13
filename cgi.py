import email.message

def parse_header(line):
    m = email.message.Message()
    m['content-type'] = line
    return m.get_content_type(), m.get_params() or {}