# Fantasy Gauntlet
Welcome to the gauntlet. Fantastical enemies await you as you travel through the foggy landscape with only spears. Your goal is to reach the pile of gold, which upon being reached, will destroy all the enemies and grant you wealth and power...

This is a fantasy game made in Pygame, as my 5th Pygame project ever! Thanks for checking it out!

## Goal
The goal is to amass the highest score possible, and generally this is done by going through the gauntlet and reaching the pile of gold at the rightmost side of it. However, your score increases by 1 every time you hit an enemy!

## Controls
Use arrow keys to move and space to shoot.

## Enemies
There are two types of enemies. The first is a blue square that slowly moves towards you, resulting in instant loss for you if the touch it. I say slowly, but in reality it can be faster or slower than you - its speed is randomly chosen upon generation. 

However, there is a much faster enemy, a purple square. This one is dangerous because although it does not follow you, it moves extremely quickly, bouncing off the walls and level boundaries, and to make things worse, it blends in with the purple fog at the bottom of the screen! Upon contact with it, you instantly lose and must restart.

Upon player contact with an enemy, the player disappears and is replaced with a particle explosion.

## Projectiles
When you shoot a projectile, the projectile travels in the direction that you are moving in. The direction is decided on the keys you are pressing, and direction can be both diagonal and orthogonal! This means that the projectile can travel in both orthogonal and diagonal directions, which can be good or bad depending on how you look at it.

Upon projectile contact with a wall, the projectile will disappear and nothing else happens. Upon projectile contact with an enemy, however, the enemy disappears and is replaced with a particle explosion. The projectile does not collide with the goal.

## Running the Game
The demo link is here: https://github.com/moosespy/fantasy_game/releases/tag/v1.0.0. Click the link and click on FantasyGauntlet.exe, which will open a Windows executable for you to run.

## Other Features
The walls randomly generate themselves, which is pretty cool. The pile of gold also randomly generates somewhere on the right side of the map.

There is a restart function, allowing you to restart the game with 0 points whether or not you lose or win.

The game screen scrolls, which is still a relatively new concept for me! This is the first game I've done with both an x-scroll and a y-scroll, and it seems to have turned out well!

Most objects in the game are made with object-oriented programming (OOP), resulting in a player class, wall class, two enemy classes, projectile class, particle class, and a goal class!
