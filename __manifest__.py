# -*- coding: utf-8 -*-
{
    'name' : 'Hotel Management System',
    'author' : 'Pyae Sone Hein',
    'version' : '1.0',
    'summary': 'Hotel Management System with Dashboard',
    'sequence': -1,
    'description': """This Module is for managing Hotel Rooms and Guests""",
    'category': 'Host',
    'depends' : ['web','base'],
    'data': [
        'security/ir.model.access.csv',
        "data/ir_sequence_data.xml",
        'views/hotel_rooms.xml',
        'views/hotel_floors.xml',
        'views/booking.xml',
        'views/booking_guest_line.xml',
        'views/hotel_guest.xml',
        'views/menus.xml',
    ],
    'demo': [
    ],
    'installable': True,
    'application': True,
    'assets': {
        'web.assets_backend': [
            # 'hotel_management_system/static/src/components/*/*.js',
            # 'hotel_management_system/static/src/components/*/*.xml',
            # 'hotel_management_system/static/src/components/*/*.scss',
        ],
    },
    'license': 'LGPL-3',
}