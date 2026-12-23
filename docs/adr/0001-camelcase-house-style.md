# camelCase house style

The plugin's Python code uses camelCase names (`checkRoute`, `_isRouteDecorator`, `ErrVisitor`) instead of PEP8 snake_case. It lints the PlayetMgr backend, whose house style is camelCase; one consistent style across the plugin and the code it lints was chosen over PEP8 conformance. This is deliberate — do not rename to snake_case without changing the backend style too.
