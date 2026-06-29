from math import ceil


def paginate(query, page: int = 1, limit: int = 10):

    total_records = query.count()

    total_pages = ceil(total_records / limit) if total_records else 1

    data = query.offset(
        (page - 1) * limit
    ).limit(limit).all()

    return {
        "total_records": total_records,
        "total_pages": total_pages,
        "current_page": page,
        "limit": limit,
        "data": data
    }