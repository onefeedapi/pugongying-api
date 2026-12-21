from datetime import datetime
import re


def consume(job, response, state, config):
    for item in response['data']['items']:
        if not item.get('id'):
            raise ValueError('Missing record ID')
        row = project(item, config)
        if row is not None:
            state['rows'].setdefault(str(item['id']), row)
    page = response['page']
    if page['has_more'] is False:
        return True
    cursor = page['next_cursor']
    if not cursor or cursor in state['seen']:
        raise ValueError('Missing or repeated cursor')
    state['cursor'] = cursor
    state['seen'].append(cursor)
    if page.get('cursor_expires_at'):
        state['expires'] = datetime.fromisoformat(page['cursor_expires_at'].replace('Z', '+00:00')).timestamp()
    return False


def files(folder, state, save):
    pass

NAME = 'pgy-video-rate'
COLUMNS = 'id name video_cny median_reads median_engagements cny_per_1000_reads'.split()


def plan(c):
    if not c['query'].strip() or not all(type(c[k]) is int and c[k] > 0 for k in ('rate_max', 'median_reads_min')):
        raise ValueError('Set a topic, positive rate ceiling and median read floor')
    return [('xiaohongshu/pgy/creators/search', dict(query=c['query'], type='video',
             rate_max=c['rate_max'], median_reads_min=c['median_reads_min']), '0.04')]


def project(item, c):
    ext = item.get('ext') or {}
    reads = ext.get('median_reads')
    rate = ext.get('video_rate')
    if reads is None or reads < c['median_reads_min'] or not re.fullmatch(r'\d+(\.\d+)?', str(rate)):
        return None
    if float(rate) > c['rate_max']:
        return None
    return dict(id=item['id'], name=item.get('name'), video_cny=rate, median_reads=reads,
                median_engagements=ext.get('median_engagements'),
                cny_per_1000_reads=round(1000 * float(rate) / reads, 2))
