# Ambient Light Simple brick

Sample brick for Arduino App Lab, used to test the App Bricks registry: the smallest kind of brick, Python only, with no container, no variables and no dependencies.

```
src/ambient_light_simple/   the brick module: __init__.py, brick_config.yaml, README.md (the brick documentation)
examples/basic/             an App Lab app printing the readings
docs/API.md                 the API the brick provides
LICENSE                     MPL-2.0
.github/workflows/release.yml   the registry release workflow, copied from templates/release.yml
```

Publish a release whose tag equals `version` in `src/ambient_light_simple/brick_config.yaml`: the [release workflow](.github/workflows/release.yml) builds and checks the zip, attaches it to the release and adds the submission link to the release notes.
