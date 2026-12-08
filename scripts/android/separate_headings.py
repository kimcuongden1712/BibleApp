"""Separate source-font headings without guessing from Vietnamese wording.

Raw source spans remain reconstructable. Runtime offsets use UTF-16 for Android.
"""
import hashlib


def sha_text(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def project_text(original, edits, removals):
    """Apply non-overlapping metadata removal and spacing overlay to raw text."""
    operations=[(r['start'],r['end'],'',r) for r in removals]
    for edit in edits:
        start=edit['originalOffset'];end=start+len(edit['before'])
        if any(r['start']<=start and end<=r['end'] for r in removals):continue
        operations.append((start,end,edit['after'],None))
    output=[];cursor=0;length=0
    for start,end,value,removal in sorted(operations,key=lambda item:(item[0],item[1])):
        if start<cursor:raise ValueError('Heading/spacing operations overlap')
        output.append(original[cursor:start]);length+=start-cursor
        if removal is not None:removal['displayOffset']=length
        output.append(value);length+=len(value);cursor=end
    output.append(original[cursor:])
    return ''.join(output)


def separate_source_headings(data, source_map, pages, typography):
    rows={(page['page'],number):text for page in pages for number,text in enumerate(page['text'].splitlines(),1)}
    if len(typography['pages'])!=len(pages):raise ValueError('Typography does not cover every PDF page')
    styles={}
    for page,source in zip(typography['pages'],pages):
        if page['page']!=source['page'] or page['text_sha256']!=sha_text(source['text']):
            raise ValueError('Typography source-page checksum mismatch')
        if not page['visitor_reconstructs_text']:raise ValueError('Unverified typography page')
        for line in page['styled_lines']:
            key=(page['page'],line['line'])
            if rows[key]!=line['text']:raise ValueError('Typography line anchor changed')
            styles[key]=line
    maps={(c['bookId'],c['chapter']):c for c in source_map['chapters']}
    markers={(v['sourceMarker']['page'],v['sourceMarker']['line']) for c in source_map['chapters'] for v in c['verseSources']}
    all_sections=[];removed_rows=set();within=0

    def groups(parts):
        result=[]
        for part in parts:
            if not part['text'].strip():continue
            previous=result[-1][-1] if result else None
            adjacent=previous is not None and part['page']==previous['page'] and part['line']==previous['line']+1
            prev_italic=previous is not None and styles.get((previous['page'],previous['line']),{}).get('all_italic',False)
            current_italic=styles.get((part['page'],part['line']),{}).get('all_italic',False)
            # An italic range completes its preceding title. A subsequent title
            # begins another section (Numbers1 is the primary regression case).
            if adjacent and not (prev_italic and not current_italic):result[-1].append(part)
            else:result.append([part])
        return result

    def title(parts):
        value=''
        for part in parts:
            text=part.get('displayText',part['text']).strip()
            italic=styles.get((part['page'],part['line']),{}).get('all_italic',False)
            delimiter=' ' if italic and text.startswith('(') else '\n'
            value+=(delimiter if value else '')+text
        return value

    for chapter in data['chapters']:
        mapped=maps[chapter['bookId'],chapter['chapter']]
        sections=[];sources=[]
        prefix_parts=[]
        for span in [span for group in mapped['prefixSources'] for span in group]:
            text=rows[span['page'],span['line']][span['columnStart']-1:span['columnEndExclusive']-1]
            prefix_parts.append({'page':span['page'],'line':span['line'],'text':text,'sourceSpan':span})
        for parts in groups(prefix_parts):
            identifier=f"HEAD-P{parts[0]['page']}-L{parts[0]['line']}"
            sections.append({'id':identifier,'title':title(parts),'beforeVerse':chapter['verses'][0]['number'],
                             'sourcePages':sorted({p['page'] for p in parts}),'kind':'source_heading_or_note'})
            sources.append({'id':identifier,'parts':parts,'classification':'chapter_prefix_preserved'})

        for index,(verse,mapping) in enumerate(zip(chapter['verses'],mapped['verseSources'])):
            original=mapping.get('originalText',verse['text'])
            edits=mapping.get('editorialCorrections',[])
            removals=[];offset=0
            for span in mapping['sourceLines']:
                key=(span['page'],span['line']);style=styles.get(key,{})
                size=span['columnEndExclusive']-span['columnStart'];end=offset+size+int(span['newlineAfter'])
                if style.get('all_bold') and key not in markers:
                    part={'page':key[0],'line':key[1],'text':original[offset:offset+size],
                          'start':offset,'end':end,'sourceSpan':span}
                    local=part['text']
                    for edit in sorted(edits,key=lambda e:e['originalOffset'],reverse=True):
                        start=edit['originalOffset'];stop=start+len(edit['before'])
                        if offset<=start and stop<=offset+size:
                            local=local[:start-offset]+edit['after']+local[stop-offset:]
                    part['displayText']=local
                    removals.append(part);removed_rows.add(key)
                offset=end
            if not removals:continue
            verse['text']=project_text(original,edits,removals)
            if not verse['text'].strip():raise ValueError('Heading separation emptied a scripture unit')
            mapping['originalText']=original
            mapping['headingRemovals']=[{key:r[key] for key in ['page','line','start','end']} for r in removals]
            mapping['display_text_sha256']=sha_text(verse['text'])
            for parts in groups(removals):
                position=parts[0]['displayOffset']
                identifier=f"HEAD-P{parts[0]['page']}-L{parts[0]['line']}"
                section={'id':identifier,'title':title(parts),'sourcePages':sorted({p['page'] for p in parts}),
                         'kind':'source_font_bold_heading'}
                if not verse['text'][:position].strip():section['beforeVerse']=verse['number']
                elif not verse['text'][position:].strip() and index+1<len(chapter['verses']):
                    section['beforeVerse']=chapter['verses'][index+1]['number']
                else:
                    section.update({'withinVerse':verse['number'],'placement':'at_offset',
                                    'offset':len(verse['text'][:position].encode('utf-16-le'))//2})
                    within+=1
                sections.append(section)
                sources.append({'id':identifier,'parts':[{k:v for k,v in part.items() if k!='displayOffset'} for part in parts],
                    'classification':'all_nonspace_glyphs_bold_in_pdf_no_verse_marker_on_line'})
        # A generated title is navigation metadata; source headings appear once.
        chapter['title']=f"{chapter['bookName']} {chapter['chapter']}"
        chapter['sections']=sections
        chapter['notes_status']='source_font_headings_separated_with_provenance_not_full_proofreading'
        mapped['sectionSources']=sources
        all_sections.extend(sources)
    identifiers=[s['id'] for s in all_sections]
    if len(identifiers)!=len(set(identifiers)):raise ValueError('Duplicate heading identity')
    data['source']['notes_status']='source_font_headings_separated_with_provenance_not_full_proofreading'
    return {'method':'full_pdf_font_scan_and_exact_source_columns','pages_scanned':len(pages),
            'section_count':len(all_sections),'body_heading_lines_separated':len(removed_rows),
            'within_verse_sections':within,'source_page_text_checksums_match':True,
            'limitations':['Font-based structural audit, not full scripture proofreading or licensing approval.',
                           'Non-bold ambiguous body text is preserved rather than guessed into a heading.']}
