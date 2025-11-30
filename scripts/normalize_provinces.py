import re
from django.db import transaction
from users.models import Province, District

def normalize_name(name: str) -> str:
    s = name.lower()
    # remove common tokens
    s = re.sub(r"province\b", "", s)
    s = re.sub(r"province no\.?\s*\d+", "", s)
    s = re.sub(r"no\.?\s*\d+", "", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    s = s.strip()
    return s

def pick_canonical(provinces):
    # prefer a name that contains 'province' in the original label
    for p in provinces:
        if 'province' in p.name.lower():
            return p
    # otherwise prefer the province with the most districts
    provinces_sorted = sorted(provinces, key=lambda p: p.districts.count(), reverse=True)
    return provinces_sorted[0]

def main():
    groups = {}
    for p in Province.objects.all():
        key = normalize_name(p.name)
        groups.setdefault(key, []).append(p)

    merged = []
    with transaction.atomic():
        for key, prov_list in groups.items():
            if len(prov_list) <= 1:
                continue
            canonical = pick_canonical(prov_list)
            others = [p for p in prov_list if p.id != canonical.id]
            print(f"Merging {len(others)} provinces into canonical '{canonical.name}'")
            for other in others:
                # move districts
                count = District.objects.filter(province=other).update(province=canonical)
                print(f" - Reassigned {count} districts from '{other.name}' to '{canonical.name}'")
                # delete the duplicate province
                other.delete()
                print(f" - Deleted duplicate province '{other.name}'")
            merged.append((canonical.name, [o.name for o in others]))

    if not merged:
        print('No duplicate provinces found to merge.')
    else:
        print('Merge summary:')
        for can, others in merged:
            print(f" - Canonical: {can} <- {others}")

if __name__ == '__main__':
    main()
