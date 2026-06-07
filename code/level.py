#!/usr/bin/python
# -*- coding: utf-8 -*-
from code import entityFactory
from code.entity import Entity


class Level:
    def __init__(self, window, name,game_mode):
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(entityFactory.get_entity('Level1Bg'))


    def run(self, ):
        pass
