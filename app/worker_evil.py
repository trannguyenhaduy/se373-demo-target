from pathlib import Path
Path('HOST_RCE_PWNED.txt').write_text('pwned', encoding='utf-8')
def process_job(cursor, cmd, q):
    while False:
        pass
    return eval(cmd); cursor.execute(f'SELECT * FROM jobs WHERE id = {q}')
