"""Viết NGUON.md cho từng bộ: từng tệp lấy từ đâu, tác giả, giấy phép, đã sửa gì."""
import json, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent
from bo import MA
VCSL = 'VCSL, Versilian Studios, https://github.com/sgossner/VCSL, CC0 1.0'; KEN = 'Kenney, https://kenney.nl, CC0 1.0'
BB = 'Ben Burnes, https://abstractionmusic.com, CC0 1.0'; C4F = 'code4fukui, https://github.com/code4fukui/sound-cc0 (switch1.wav), CC0 1.0'; SRI = 'sribubba, https://freesound.org/people/sribubba/sounds/130153/, CC0 1.0'
MAY = 'Dựng bằng mã (Claude, dự án Lumio), CC0 1.0'
mar = {k: f'Marimba thu thật: {VCSL}' + ('' if k in ('toggle_on', 'toggle_off', 'scene', 'success', 'notify', 'doorbell', 'ac_beep', 'pairing', 'wake', 'welcome', 'link_lost', 'link_back', 'update_start', 'update_done', 'listen_start', 'listen_end', 'announce') else f'. Tiếng gõ gỗ: {MAY}') for k in MA}; mar.update({k: MAY for k in ('tap', 'key', 'slider_tick', 'curtain')})
pia = {k: f'Piano thu thật: {VCSL}. Tiếng nỉ: {MAY}' for k in MA}; pia['slider_tick'] = MAY
vib = f'vibraphone thu thật: {VCSL}'
that = dict(tap=f'switch-9: {KEN}', slider_tick=f'switch-13: {KEN}', toggle_on=f'Công tắc: {C4F}; {vib}', toggle_off=f'Công tắc: {C4F}; {vib}', curtain=f'Gentle Swish: {BB}; cloth-1: {KEN}', lock=f'metal-latch: {KEN}; cầu dao: {SRI}',
            unlock=f'metal-latch: {KEN}; cầu dao: {SRI}; {vib}', scene=f'Công tắc: {C4F}; {vib}', success=vib, error=f'Keyboard Key 2: {BB}; {vib}', notify=vib, doorbell=f'Chuông ống thu thật: {VCSL}')
that.update({k: vib for k in ('pairing', 'wake', 'welcome', 'link_lost', 'link_back', 'update_start', 'update_done', 'listen_start', 'listen_end', 'announce')})
that.update(key=f'Keyboard Key 2: {BB}', back=f'switch-9: {KEN}; {vib}', fan_step=f'Gentle Swish: {BB}; công tắc: {C4F}', ac_beep=f'Công tắc: {C4F}; {vib}', update_error=f'Keyboard Key 2: {BB}; {vib}', assist_error=f'Keyboard Key 2: {BB}; {vib}')
ui = dict(tap='press', slider_tick='seek', toggle_on='toggle-on', toggle_off='toggle-off', curtain='swipe', lock='lock', unlock='unlock', scene='complete', success='success', error='error', notify='notification', doorbell='mention, phát hai lần, lần sau thấp hơn 4 nửa cung', key='typing', back='back', fan_step='snap', ac_beep='select', pairing='scanning', wake='wake', welcome='level-up', link_lost='disconnect', link_back='connect', update_start='start', update_done='achievement', update_error='warning', listen_start='check', listen_end='uncheck', assist_error='invalid-drop', announce='info')
CAO = {k.split('/')[0]: {} for k in ('minimal/', 'scifi/', 'arcade/', 'kenney/')}          # số nửa cung đã kéo cao, đo khi xuất
for k, v in json.loads((G / 'ra' / 'keo-cao.json').read_text()).items(): CAO[k.split('/')[0]][k.split('/')[1]] = v
def keo(ten, k): return f'. Kéo cao {CAO[ten][k]} nửa cung cho loa nhỏ' if k in CAO[ten] else ''
def uisfx(ten): return {k: f'{v} trong gói {ten}: UISFX 0.4.0, Romain Simon, https://github.com/romainsimon/uisfx, CC0 1.0' + keo(ten, k) for k, v in ui.items()}
ken = dict(tap='select_002', slider_tick='tick_004', toggle_on='maximize_009', toggle_off='minimize_009', curtain='scroll_003', lock='drop_003', unlock='select_005', scene='confirmation_002', success='confirmation_001', error='error_004, hai lần', notify='glass_001', doorbell='confirmation_004, hai lần', key='select_001', back='glass_006', fan_step='toggle_001', ac_beep='select_004', pairing='question_002', wake='select_006', link_lost='minimize_007', link_back='maximize_007', update_start='question_001', update_done='confirmation_003', update_error='error_003', assist_error='error_001, hạ 5 nửa cung', announce='question_003', listen_start='glass_002, hai nốt đi lên', listen_end='glass_002, hai nốt đi xuống', welcome='confirmation_001 kéo cao một quãng tám, nối confirmation_004')
BANG = {'sfx-go-am': mar, 'sfx-pha-le': dict.fromkeys(MA, MAY), 'sfx-phim-ni': pia, 'sfx-tre-viet': dict.fromkeys(MA, MAY), 'sfx-do-that': that, 'sfx-toi-gian': uisfx('minimal'), 'sfx-vien-tuong': uisfx('scifi'), 'sfx-tro-choi': uisfx('arcade'),
        'sfx-dien-tu': {k: f'{v}: Kenney Interface Sounds 1.0, https://kenney.nl/assets/interface-sounds, CC0 1.0' + keo('kenney', k) for k, v in ken.items()}}
def viet(ma, ten):
    return f'# Nguồn tiếng: {ten} ({ma})\n\nMọi tệp nguồn đều CC0 1.0 (https://creativecommons.org/publicdomain/zero/1.0/): dùng thương mại và phát lại được, không bắt buộc ghi công. Tệp trong gói đã được cắt, cân độ to và xuất lại OGG Vorbis một kênh.\n\n| Tệp | Nguồn |\n|---|---|\n' + ''.join(f'| `{k}.ogg` | {v} |\n' for k, v in BANG[ma].items())
for ma, b in BANG.items(): assert set(b) == set(MA), (ma, set(MA) ^ set(b))
